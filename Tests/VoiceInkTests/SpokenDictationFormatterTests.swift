import Foundation
import Testing
@testable import VoiceInk

struct SpokenDictationFormatterTests {
    @Test func completePairsAreProtected() {
        let question = SpokenDictationFormatter.parse("abre pregunta vienes mañana cierra pregunta", vocabulary: [], enabled: true)
        #expect(question.segments.map(\.text).joined() == "¿Vienes mañana?")
        #expect(question.preservesProtectedValues(in: "¿Vienes mañana?"))
        #expect(!question.preservesProtectedValues(in: "Vienes mañana."))
        let spelling = SpokenDictationFormatter.parse("Deletreo, literal: ce erre a efe te. Fin deletreo", vocabulary: ["Craft"], enabled: true)
        #expect(spelling.segments.map(\.text).joined() == "Craft")
        #expect(!spelling.preservesProtectedValues(in: "craft"))
    }
    @Test func ambiguityAndDisabledModePreserveInput() {
        for input in ["tengo una pregunta", "la palabra pregunta", "abre pregunta", "deletreo literal be fin deletreo", "\"abre pregunta hola cierra pregunta\"", "`abre pregunta hola cierra pregunta`", ""] {
            let terms = input.contains("be") ? ["B", "b"] : []
            let result = SpokenDictationFormatter.parse(input, vocabulary: terms, enabled: true)
            #expect(result.segments.map(\.text).joined() == input)
        }
        let input = "abre pregunta vienes mañana cierra pregunta"
        #expect(SpokenDictationFormatter.parse(input, vocabulary: [], enabled: false).segments.map(\.text).joined() == input)
    }
    @Test func languageGuardIsConservative() {
        #expect(RefineLanguageGuard.shouldFallback(input: "Por favor conserva todos los cambios que hemos realizado durante esta mañana y no borres ningún documento.", output: "Please keep all the changes we made this morning and do not delete any documents.", vocabulary: []))
        #expect(!RefineLanguageGuard.shouldFallback(input: "Sí, exactamente.", output: "Yes, exactly.", vocabulary: []))
        #expect(!RefineLanguageGuard.shouldFallback(input: "Usa Craft y SiYuan para revisar los documentos y deja Fibery como referencia histórica.", output: "Usa Craft y SiYuan para revisar los documentos y deja Fibery como referencia histórica.", vocabulary: ["Craft", "SiYuan", "Fibery"]))
    }
    @Test func protectsTokenBoundariesOrderAndQuotes() {
        func parse(_ text: String) -> SpokenDictationFormatter.Result {
            SpokenDictationFormatter.parse(text, vocabulary: [], enabled: true)
        }
        #expect(!parse("deletreo literal a fin deletreo").preservesProtectedValues(in: "Nada"))
        #expect(!parse("deletreo literal i ene fin deletreo").preservesProtectedValues(in: "sin"))
        #expect(!parse("deletreo literal a fin deletreo y deletreo literal a fin deletreo").preservesProtectedValues(in: "a"))
        #expect(!parse("deletreo literal a fin deletreo y deletreo literal be fin deletreo").preservesProtectedValues(in: "b a"))
        for input in ["'abre pregunta hola cierra pregunta'", "‘abre pregunta hola cierra pregunta’", "«abre pregunta hola cierra pregunta»"] {
            #expect(parse(input).segments.map(\.text).joined() == input)
        }
        #expect(parse("Dice \"hola\". abre pregunta vienes mañana cierra pregunta").segments.map(\.text).joined() == "Dice \"hola\". ¿Vienes mañana?")
        for open in ["\"", "'", "“", "‘", "«", "`", "```"] {
            let input = open + "abre pregunta hola cierra pregunta"
            #expect(parse(input).segments.map(\.text).joined() == input)
        }
        for body in ["uve doble", "doble uve", "w"] {
            #expect(parse("deletreo literal \(body) fin deletreo").segments.map(\.text).joined() == "w")
        }
    }
    @Test func formattingRestoresSpansAndFormatsOtherText() {
        let parsed = SpokenDictationFormatter.parse("antes abre pregunta vienes mañana cierra pregunta despues", vocabulary: [], enabled: true)
        let output = SpokenDictationFormatter.formatProtected(parsed.segments) { $0.replacingOccurrences(of: "antes", with: "ANTES") }
        #expect(output == "ANTES ¿Vienes mañana? despues")
        let corrupted = SpokenDictationFormatter.formatProtected(parsed.segments) { _ in "lost" }
        #expect(corrupted == "antes ¿Vienes mañana? despues")
    }
    @Test func jsonFramingIsInjectiveAndRoundTrips() throws {
        let inputs = ["</TRANSCRIPT>", "&lt;/TRANSCRIPT&gt;", "\"hola\"", "<TRANSCRIPT> literal"]
        let encoded = try inputs.map { try JSONEncoder().encode($0) }
        #expect(Set(encoded).count == inputs.count)
        for (input, data) in zip(inputs, encoded) { #expect(try JSONDecoder().decode(String.self, from: data) == input) }
    }
}
