#!/usr/bin/env swift
import AppKit
import CoreImage
import CoreImage.CIFilterBuiltins
import Foundation
import Vision

// Usage: swift person_cutout.swift <input_frame.png> <output_cutout.png> [--halftone]
guard CommandLine.arguments.count >= 3 else {
    fputs("Usage: swift person_cutout.swift <input.png> <output.png> [--halftone]\n", stderr)
    exit(1)
}

let inputURL = URL(fileURLWithPath: CommandLine.arguments[1])
let outputURL = URL(fileURLWithPath: CommandLine.arguments[2])
let applyHalftone = CommandLine.arguments.contains("--halftone")

guard let ciInput = CIImage(contentsOf: inputURL) else {
    fputs("Failed to load image: \(inputURL.path)\n", stderr)
    exit(1)
}

let request = VNGeneratePersonSegmentationRequest()
request.qualityLevel = .accurate
request.outputPixelFormat = kCVPixelFormatType_OneComponent8

let handler = VNImageRequestHandler(ciImage: ciInput, options: [:])
try handler.perform([request])

guard let maskPixelBuffer = request.results?.first?.pixelBuffer else {
    fputs("No person segmentation mask produced.\n", stderr)
    exit(1)
}

var maskImage = CIImage(cvPixelBuffer: maskPixelBuffer)
let scaleX = ciInput.extent.width / maskImage.extent.width
let scaleY = ciInput.extent.height / maskImage.extent.height
maskImage = maskImage.transformed(by: CGAffineTransform(scaleX: scaleX, y: scaleY))

var foreground = ciInput
if applyHalftone {
    let controls = CIFilter.colorControls()
    controls.inputImage = foreground
    controls.saturation = 0.25
    controls.contrast = 1.25
    if let contrasted = controls.outputImage {
        let dot = CIFilter.dotScreen()
        dot.inputImage = contrasted
        dot.width = 6.0
        dot.sharpness = 0.65
        if let dotted = dot.outputImage {
            let blend = CIFilter.multiplyCompositing()
            blend.inputImage = dotted.cropped(to: ciInput.extent)
            blend.backgroundImage = contrasted
            foreground = blend.outputImage ?? contrasted
        }
    }
}

let blendMask = CIFilter.blendWithMask()
blendMask.inputImage = foreground
blendMask.backgroundImage = CIImage.empty()
blendMask.maskImage = maskImage

guard let result = blendMask.outputImage?.cropped(to: ciInput.extent) else {
    fputs("Failed to composite cutout.\n", stderr)
    exit(1)
}

let context = CIContext()
guard let cgImg = context.createCGImage(result, from: ciInput.extent) else {
    fputs("Failed to render CGImage.\n", stderr)
    exit(1)
}

let rep = NSBitmapImageRep(cgImage: cgImg)
guard let pngData = rep.representation(using: .png, properties: [:]) else {
    fputs("Failed to encode PNG.\n", stderr)
    exit(1)
}

try pngData.write(to: outputURL)
print("Saved cutout -> \(outputURL.path)")
