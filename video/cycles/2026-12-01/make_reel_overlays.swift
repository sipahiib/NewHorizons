import AppKit
import Foundation

let dir = URL(fileURLWithPath: CommandLine.arguments[1], isDirectory: true)
let titleText = CommandLine.arguments[2]
try FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)

func make(_ name: String, _ paint: (CGContext) -> Void) {
    let rep = NSBitmapImageRep(
        bitmapDataPlanes: nil, pixelsWide: 1080, pixelsHigh: 1920,
        bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false,
        colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0
    )!
    NSGraphicsContext.saveGraphicsState()
    let ctx = NSGraphicsContext(bitmapImageRep: rep)!
    NSGraphicsContext.current = ctx
    ctx.cgContext.clear(CGRect(x: 0, y: 0, width: 1080, height: 1920))
    paint(ctx.cgContext)
    NSGraphicsContext.restoreGraphicsState()
    try! rep.representation(using: .png, properties: [:])!.write(to: dir.appendingPathComponent(name))
}

func centeredLabel(_ text: String, _ y: CGFloat, _ size: CGFloat) {
    let attrs: [NSAttributedString.Key: Any] = [
        .font: NSFont.boldSystemFont(ofSize: size),
        .foregroundColor: NSColor.white
    ]
    let str = NSAttributedString(string: text, attributes: attrs)
    str.draw(at: NSPoint(x: (1080 - str.size().width) / 2, y: y))
}

// Top title card: 64% opacity per PRODUCTION_SPEC.md, no series label
make("title.png") { c in
    c.setFillColor(NSColor(calibratedWhite: 0, alpha: 0.64).cgColor)
    let lines = titleText.components(separatedBy: "\\n")
    if lines.count == 1 {
        c.fill(CGRect(x: 60, y: 1580, width: 960, height: 130))
        centeredLabel(lines[0], 1620, 44)
    } else {
        c.fill(CGRect(x: 60, y: 1540, width: 960, height: 175))
        centeredLabel(lines[0], 1638, 42)
        centeredLabel(lines[1], 1574, 42)
    }
}

// Final-seconds unboxed subscription calls per PRODUCTION_SPEC.md
make("cta.png") { _ in
    centeredLabel("YouTube  @newhorizons_21", 320, 36)
    centeredLabel("Instagram  Like and follow", 268, 36)
}
