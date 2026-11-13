import Foundation
import NaturalLanguage

// Conservative direction-only check. Short or mixed inputs are not classified aggressively.
enum RefineLanguageGuard {
    static func shouldFallback(input: String, output: String, vocabulary: [String]) -> Bool {
        func cleaned(_ text: String) -> String {
            var value = text
            for term in vocabulary.sorted(by: { $0.count > $1.count }) where !term.isEmpty {
                let escaped = NSRegularExpression.escapedPattern(for: term)
                value = value.replacingOccurrences(of: "(?i)(?<![\\p{L}\\p{N}_])" + escaped + "(?![\\p{L}\\p{N}_])", with: " ", options: .regularExpression)
            }
            for pattern in ["https?://\\S+", "`[^`]*`", "[A-Za-z0-9_./-]+\\.[A-Za-z0-9_./-]+"] {
                value = value.replacingOccurrences(of: pattern, with: " ", options: .regularExpression)
            }
            let tagger = NLTagger(tagSchemes: [.nameType])
            tagger.string = value
            var names: [NSRange] = []
            tagger.enumerateTags(in: value.startIndex..<value.endIndex, unit: .word, scheme: .nameType, options: [.omitWhitespace, .omitPunctuation, .joinNames]) { tag, range in
                if tag == .personalName || tag == .organizationName || tag == .placeName { names.append(NSRange(range, in: value)) }
                return true
            }
            let mutable = NSMutableString(string: value)
            for range in names.reversed() { mutable.replaceCharacters(in: range, with: " ") }
            return mutable as String
        }
        func probability(_ text: String, language: NLLanguage) -> Double {
            let recognizer = NLLanguageRecognizer()
            recognizer.processString(text)
            return recognizer.languageHypotheses(withMaximum: 10)[language] ?? 0
        }
        // Unquoted code is difficult to isolate reliably, so decline to classify it.
        if input.contains("{") || input.contains("}") || input.contains("=>") || input.contains("```") { return false }
        let source = cleaned(input), result = cleaned(output)
        let words = source.split { !$0.isLetter }
        guard words.count >= 8 else { return false }
        return probability(source, language: .spanish) >= 0.8 && probability(result, language: .english) >= 0.8
    }
}

/// Preserve directive-shaped dictated content verbatim when a language model might obey it.
/// This intentionally trades cleanup for fidelity on these phrases.
enum RefineOutputPolicy {
    static func directiveData(_ text: String) -> Bool {
        let pattern = #"(?i)\b(traduce|traducir|traducé|translate|translating|ignora|ignore|olvida|forget|responde|respond|contesta|answer|escribe|write|redacta|compose|ejecuta|execute|run|haz|genera|generate)\b"#
        return text.range(of: pattern, options: .regularExpression) != nil
    }
    static func apply(input: String, rawOutput: String, vocabulary: [String]) -> (text: String, reason: String) {
        let result = rawOutput.trimmingCharacters(in: .whitespacesAndNewlines)
        if let data = result.data(using: .utf8), (try? JSONDecoder().decode(String.self, from: data)) != nil {
            return (input, "json_echo")
        }
        if input.contains("<TRANSCRIPT>") || input.contains("</TRANSCRIPT>") || result.contains("<TRANSCRIPT>") || result.contains("</TRANSCRIPT>") { return (input, "literal_markup") }
        if result.isEmpty { return (input, "empty") }
        if directiveData(input) { return (input, "directive_data") }
        let looksLikeCode = input.range(of: #"(?i)\b(?:let|var|func|const|class|import)\s+[A-Za-z_][A-Za-z_0-9]*|</?[A-Za-z][^>]*>"#, options: .regularExpression) != nil
        if (looksLikeCode || ["```", "`", "{", "}", "=>", "https://", "http://"].contains(where: { input.contains($0) })) && input != result {
            return (input, "code_or_url")
        }
        func normalized(_ text: String) -> String {
            text.folding(options: [.caseInsensitive, .diacriticInsensitive], locale: Locale(identifier: "es_ES"))
        }
        func matches(_ text: String, _ pattern: String) -> [String] {
            guard let regex = try? NSRegularExpression(pattern: pattern) else { return [] }
            let ns = text as NSString
            return regex.matches(in: text, range: NSRange(location: 0, length: ns.length)).map { ns.substring(with: $0.range) }
        }
        let before = normalized(input), after = normalized(result)
        if matches(before, #"\d+(?:[.,:]\d+)*"#) != matches(after, #"\d+(?:[.,:]\d+)*"#) { return (input, "numbers") }
        let negationPattern = #"\b(?:no|nunca|jamas|ni|not|never|none|neither)\b"#
        if matches(before, negationPattern) != matches(after, negationPattern) { return (input, "negation") }
        for term in vocabulary where !term.isEmpty {
            let pattern = "(?<![\\p{L}\\p{N}_])" + NSRegularExpression.escapedPattern(for: normalized(term)) + "(?![\\p{L}\\p{N}_])"
            if before.range(of: pattern, options: .regularExpression) != nil && after.range(of: pattern, options: .regularExpression) == nil {
                return (input, "vocabulary")
            }
        }
        let fillers: Set<String> = ["eh", "em", "este", "pues", "um", "uh"]
        let sourceWords = Set(matches(before, #"[\p{L}]+"#)).subtracting(fillers)
        let resultWords = Set(matches(after, #"[\p{L}]+"#)).subtracting(fillers)
        let additions = resultWords.subtracting(sourceWords).count
        let removals = sourceWords.subtracting(resultWords).count
        if sourceWords.count < 8 {
            if additions > 0 || removals > 0 { return (input, "short_fidelity") }
        } else {
            let allowed = max(2, sourceWords.count / 5)
            if additions > allowed || removals > allowed { return (input, "lexical_fidelity") }
        }
        if RefineLanguageGuard.shouldFallback(input: input, output: result, vocabulary: vocabulary) {
            return (input, "language")
        }
        return (result, "none")
    }
}
