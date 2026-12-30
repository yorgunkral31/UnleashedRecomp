import Metal
import Foundation
let dir = CommandLine.arguments[1]
guard let device = MTLCreateSystemDefaultDevice() else { print("no Metal device"); exit(2) }
print("device:", device.name, "| os:", ProcessInfo.processInfo.operatingSystemVersionString)
var ok = [String: Int](), bad = [String: Int](), firstError = ""
for f in try! FileManager.default.contentsOfDirectory(atPath: dir).sorted() {
    let group = String(f.prefix(1))
    do {
        let lib = try device.makeLibrary(URL: URL(fileURLWithPath: dir + "/" + f))
        // Only plain functions can be made without specialization constants; loading the library is the version check.
        _ = lib.functionNames
        ok[group, default: 0] += 1
    } catch { bad[group, default: 0] += 1; if firstError.isEmpty { firstError = "\(error)" } }
}
print("loaded (0 = app shaders, 1 = game shaders):", ok, "failed:", bad)
if !firstError.isEmpty { print("first error:", firstError) }
