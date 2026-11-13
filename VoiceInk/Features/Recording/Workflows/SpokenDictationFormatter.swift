import Foundation

/// Parses complete explicit pairs outside quotation and code ranges.
enum SpokenDictationFormatter {
    struct Segment {
        let text: String
        let protected: Bool
    }
    struct Result {
        let segments: [Segment]
        var protectedValues: [String] { segments.filter(\.protected).map(\.text) }
        func preservesProtectedValues(in output: String) -> Bool {
            let ns = output as NSString
            var location = 0
            for value in protectedValues where !value.isEmpty {
                let escaped = NSRegularExpression.escapedPattern(for: value)
                let leading = value.first?.isLetter == true || value.first?.isNumber == true ? "(?<![\\p{L}\\p{N}_])" : ""
                let trailing = value.last?.isLetter == true || value.last?.isNumber == true ? "(?![\\p{L}\\p{N}_])" : ""
                guard let regex = try? NSRegularExpression(pattern: leading + escaped + trailing),
                    let match = regex.firstMatch(in: output, range: NSRange(location: location, length: ns.length - location)) else { return false }
                location = match.range.location + match.range.length
            }
            return true
        }
    }

    static func formatProtected(_ segments: [Segment], using format: (String) -> String) -> String {
        let unformatted = segments.map(\.text).joined()
        var placeholders: [(String, String)] = []
        let masked = segments.map { segment -> String in
            guard segment.protected, !segment.text.isEmpty else { return segment.text }
            var marker: String
            repeat { marker = "VOICEINKPROTECTED" + UUID().uuidString.replacingOccurrences(of: "-", with: "") + "END" }
            while unformatted.contains(marker)
            placeholders.append((marker, segment.text))
            return marker
        }.joined()
        var formatted = format(masked)
        guard placeholders.allSatisfy({ marker, _ in formatted.components(separatedBy: marker).count == 2 }) else { return unformatted }
        for (marker, value) in placeholders { formatted = formatted.replacingOccurrences(of: marker, with: value) }
        return Result(segments: segments).preservesProtectedValues(in: formatted) ? formatted : unformatted
    }

    static func parse(_ text: String, vocabulary: [String], enabled: Bool) -> Result {
        guard enabled else { return Result(segments: [Segment(text: text, protected: false)]) }
        let ns = text as NSString
        var result: [Segment] = [], offset = 0
        for range in quotedRanges(in: text) {
            let chunk = ns.substring(with: NSRange(location: offset, length: range.location - offset))
            result.append(contentsOf: parseUnquoted(chunk, vocabulary: vocabulary))
            result.append(Segment(text: ns.substring(with: range), protected: true))
            offset = range.location + range.length
        }
        result.append(contentsOf: parseUnquoted(ns.substring(from: offset), vocabulary: vocabulary))
        return Result(segments: result)
    }

    /// A missing closing delimiter protects the remainder of the input, including markers.
    private static func quotedRanges(in text: String) -> [NSRange] {
        var ranges: [NSRange] = []
        var cursor = text.startIndex
        let pairs: [Character: Character] = ["\"": "\"", "'": "'", "“": "”", "‘": "’", "«": "»", "`": "`"]
        func isIntrawordApostrophe(_ index: String.Index) -> Bool {
            guard index > text.startIndex else { return false }
            let next = text.index(after: index)
            guard next < text.endIndex else { return false }
            return text[text.index(before: index)].isLetter && text[next].isLetter
        }
        while cursor < text.endIndex {
            let opening = text[cursor]
            guard let closing = pairs[opening], !(opening == "'" && isIntrawordApostrophe(cursor)) else {
                cursor = text.index(after: cursor); continue
            }
            let start = cursor
            if opening == "`" && text[cursor...].hasPrefix("```") {
                let contentStart = text.index(cursor, offsetBy: 3)
                if let close = text.range(of: "```", range: contentStart..<text.endIndex) { cursor = close.upperBound }
                else { cursor = text.endIndex }
            } else {
                cursor = text.index(after: cursor)
                while cursor < text.endIndex {
                    if text[cursor] == closing && !(closing == "'" && isIntrawordApostrophe(cursor)) {
                        cursor = text.index(after: cursor); break
                    }
                    cursor = text.index(after: cursor)
                }
            }
            ranges.append(NSRange(start..<cursor, in: text))
        }
        return ranges
    }

    private static func parseUnquoted(_ text: String, vocabulary: [String]) -> [Segment] {
        let markerPattern = "(?i)\\b(?:abre[\\s\\p{P}]+pregunta|cierra[\\s\\p{P}]+pregunta|deletreo[\\s\\p{P}]+literal|fin[\\s\\p{P}]+deletreo)\\b"
        let ns = text as NSString
        let markerCount = (try? NSRegularExpression(pattern: markerPattern))?.numberOfMatches(in: text, range: NSRange(location: 0, length: ns.length)) ?? 0
        let pattern = "(?i)\\b(abre[\\s\\p{P}]+pregunta|deletreo[\\s\\p{P}]+literal)\\b([\\s\\S]*?)\\b(cierra[\\s\\p{P}]+pregunta|fin[\\s\\p{P}]+deletreo)\\b"
        guard let regex = try? NSRegularExpression(pattern: pattern) else { return [Segment(text: text, protected: false)] }
        let matches = regex.matches(in: text, range: NSRange(location: 0, length: ns.length))
        guard matches.count * 2 == markerCount else { return [Segment(text: text, protected: markerCount > 0)] }
        var segments: [Segment] = [], offset = 0
        for match in matches {
            let opener = ns.substring(with: match.range(at: 1)).lowercased()
            let closer = ns.substring(with: match.range(at: 3)).lowercased()
            let question = opener.hasPrefix("abre") && closer.hasPrefix("cierra")
            let spelling = opener.hasPrefix("deletreo") && closer.hasPrefix("fin")
            guard question || spelling else { return [Segment(text: text, protected: true)] }
            let body = ns.substring(with: match.range(at: 2)).trimmingCharacters(in: .whitespacesAndNewlines.union(.punctuationCharacters))
            guard !body.isEmpty else { return [Segment(text: text, protected: true)] }
            let replacement: String
            if question {
                replacement = "¿" + body.prefix(1).uppercased() + body.dropFirst() + "?"
            } else {
                let names: [String: String] = ["a":"a","be":"b","ce":"c","de":"d","e":"e","efe":"f","ge":"g","hache":"h","i":"i","jota":"j","ka":"k","ele":"l","eme":"m","ene":"n","eñe":"ñ","o":"o","pe":"p","cu":"q","erre":"r","ese":"s","te":"t","u":"u","uve":"v","w":"w","equis":"x","ye":"y","zeta":"z"]
                let tokens = body.lowercased().split { !$0.isLetter }.map(String.init)
                var spelled = "", index = 0
                while index < tokens.count {
                    if index + 1 < tokens.count && ((tokens[index] == "uve" && tokens[index+1] == "doble") || (tokens[index] == "doble" && tokens[index+1] == "uve")) {
                        spelled += "w"; index += 2
                    } else if let letter = names[tokens[index]] {
                        spelled += letter; index += 1
                    } else { return [Segment(text: text, protected: true)] }
                }
                guard !spelled.isEmpty else { return [Segment(text: text, protected: true)] }
                let candidates = vocabulary.filter { $0.compare(spelled, options: [.caseInsensitive, .diacriticInsensitive]) == .orderedSame }
                guard candidates.count <= 1 else { return [Segment(text: text, protected: true)] }
                replacement = candidates.first ?? spelled
            }
            segments.append(Segment(text: ns.substring(with: NSRange(location: offset, length: match.range.location - offset)), protected: false))
            segments.append(Segment(text: replacement, protected: true))
            offset = match.range.location + match.range.length
        }
        segments.append(Segment(text: ns.substring(from: offset), protected: false))
        return segments
    }
}
