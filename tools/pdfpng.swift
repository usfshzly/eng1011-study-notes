import PDFKit
import AppKit
// Usage: swift pdfpng.swift file.pdf page(1-based) scale out.png [x0 y0 x1 y1 crop fractions from top-left]
let a = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
let page = doc.page(at: Int(a[2])! - 1)!
let s = CGFloat(Double(a[3])!)
let box = page.bounds(for: .mediaBox)
var w = box.width*s, h = box.height*s
let img = NSImage(size: NSSize(width: w, height: h))
img.lockFocus()
NSColor.white.set(); NSRect(x:0,y:0,width:w,height:h).fill()
let ctx = NSGraphicsContext.current!.cgContext
ctx.scaleBy(x: s, y: s)
page.draw(with: .mediaBox, to: ctx)
img.unlockFocus()
var cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil)!
if a.count >= 9 {
  let f = a[5...8].map { CGFloat(Double($0)!) }
  w = CGFloat(cg.width); h = CGFloat(cg.height)
  cg = cg.cropping(to: CGRect(x: f[0]*w, y: f[1]*h, width: (f[2]-f[0])*w, height: (f[3]-f[1])*h))!
}
let rep = NSBitmapImageRep(cgImage: cg)
try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[4]))
