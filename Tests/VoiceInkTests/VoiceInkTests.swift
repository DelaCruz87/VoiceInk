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

    @Test func transcriptPasteFormatterAddsOnlyTranscriptLabel() {
        #expect(
            TranscriptPasteFormatter.format("Texto dictado.")
                == "Transcript\n\nTexto dictado."
        )
    }

    @Test func transcriptPasteFormatterPreservesTranscriptVerbatim() {
        #expect(
            TranscriptPasteFormatter.format("  Texto con espacios\nsegunda línea  ")
                == "Transcript\n\n  Texto con espacios\nsegunda línea  "
        )
    }

    @Test func labelledTranscriptPreservesExactPrefixWithSmartPunctuation() {
        let context = SmartPunctuation.Context(text: "before after", selection: NSRange(location: 7, length: 0))!
        let labelled = TranscriptPasteFormatter.format("  Texto dictado.  ")
        #expect(SmartPunctuation.adjusted(labelled, context: context) == labelled)
    }

    @MainActor @Test func typingNormalizationPreservesTranscriptPrefix() {
        let labelled = TranscriptPasteFormatter.format("Texto\r\nsegunda línea")
        #expect(DirectTextTyper.normalizedText(labelled) == "Transcript\n\nTexto\nsegunda línea")
    }

}
