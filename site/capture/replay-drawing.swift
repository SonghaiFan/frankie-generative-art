// Maintenance-only p5 primitive replay. No browser, network, AI or devices.
import AppKit
import Foundation
let input = URL(fileURLWithPath: CommandLine.arguments[1])
let output = URL(fileURLWithPath: CommandLine.arguments[2])
let data = try JSONSerialization.jsonObject(with: Data(contentsOf: input)) as! [String:Any]
let logicalWidth = data["width"] as! Int, logicalHeight = data["height"] as! Int
let density = data["density"] as! Int
let width = logicalWidth*density, height = logicalHeight*density
let colorSpace = CGColorSpaceCreateDeviceRGB()
let ctx = CGContext(data:nil,width:width,height:height,bitsPerComponent:8,bytesPerRow:width*4,space:colorSpace,bitmapInfo:CGImageAlphaInfo.premultipliedLast.rawValue)!
ctx.translateBy(x:0,y:CGFloat(height));ctx.scaleBy(x:CGFloat(density),y:-CGFloat(density))
ctx.setShouldAntialias(true)
func color(_ a:[Double]) -> CGColor {
 let value = NSColor(calibratedHue: CGFloat(a[0]/360), saturation:CGFloat((a.count>1 ? a[1]:0)/100), brightness:CGFloat((a.count>2 ? a[2]:a[0])/100), alpha:CGFloat((a.count>3 ? a[3]:100)/100))
 return value.usingColorSpace(.deviceRGB)!.cgColor
}
for entry in data["ops"] as! [[String:Any]] {
 let op=entry["op"] as! String, a=entry["args"] as! [Double]
 switch op {
 case "push":ctx.saveGState()
 case "pop":ctx.restoreGState()
 case "background":ctx.setFillColor(color(a));ctx.fill(CGRect(x:0,y:0,width:logicalWidth,height:logicalHeight))
 case "fill":ctx.setFillColor(color(a))
 case "stroke":ctx.setStrokeColor(color(a))
 case "strokeWeight":ctx.setLineWidth(CGFloat(a[0]))
 case "noStroke":break
 case "translate":ctx.translateBy(x:CGFloat(a[0]),y:CGFloat(a[1]))
 case "rotate":ctx.rotate(by:CGFloat(a[0]))
 case "scale":ctx.scaleBy(x:CGFloat(a[0]),y:CGFloat(a.count>1 ? a[1]:a[0]))
 case "line":ctx.move(to:CGPoint(x:a[0],y:a[1]));ctx.addLine(to:CGPoint(x:a[2],y:a[3]));ctx.strokePath()
 case "rect":ctx.fill(CGRect(x:a[0],y:a[1],width:a[2],height:a[3]))
 case "circle":ctx.fillEllipse(in:CGRect(x:a[0]-a[2]/2,y:a[1]-a[2]/2,width:a[2],height:a[2]))
 default: fatalError("Unhandled actual sketch primitive: \(op)")
 }
}
let bitmap=NSBitmapImageRep(cgImage:ctx.makeImage()!)
try bitmap.representation(using:.png,properties:[:])!.write(to:output)
print(output.path)
