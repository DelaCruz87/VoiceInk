//
//  VoiceInkTests.swift
//  VoiceInkTests
//
//  Created by Prakash Joshi on 15/10/2024.
//

import Foundation
import Testing
@testable import VoiceInk

struct VoiceInkTests {

    @Test func transcriptPasteFormatterAddsSpanishDictationHeading() {
        #expect(
            TranscriptPasteFormatter.format("Texto dictado.")
                == "Dictado:\nTexto dictado."
        )
    }

    @Test func transcriptPasteFormatterSkipsEmptyText() {
        #expect(TranscriptPasteFormatter.format("") == ""
        )
        #expect(TranscriptPasteFormatter.format(" \n  ") == "")
    }

    @Test func transcriptPasteFormatterRemovesLeadingBlankLines() {
        #expect(TranscriptPasteFormatter.format(" \n\n  Texto") == "Dictado:\n  Texto")
    }

    @Test func transcriptPasteFormatterPreservesTranscriptVerbatim() {
        #expect(
            TranscriptPasteFormatter.format("  Texto con espacios\nsegunda línea  ")
                == "Dictado:\n  Texto con espacios\nsegunda línea  "
        )
    }

    @Test func labelledTranscriptPreservesExactSpanishPrefixWithSmartPunctuation() {
        let context = SmartPunctuation.Context(text: "before after", selection: NSRange(location: 7, length: 0))!
        let labelled = TranscriptPasteFormatter.format("  Texto dictado.  ")
        #expect(SmartPunctuation.adjusted(labelled, context: context) == labelled)
    }

    @MainActor @Test func typingNormalizationPreservesSpanishDictationPrefix() {
        let labelled = TranscriptPasteFormatter.format("Texto\r\nsegunda línea")
        #expect(DirectTextTyper.normalizedText(labelled) == "Dictado:\nTexto\nsegunda línea")
    }

}
