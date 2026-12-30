# Shared tasks

| Owner | Next action | Evidence |
|---|---|---|
| Android | Compare the candidate gallery and crop blend with the deployed guard on a physical phone. | Accuracy, warm median and p95, peak and post-close memory |
| iOS | Compare physical iPhone results with the simulator reports below. | Record warm latency, memory and independent accuracy |
| Both | Validate on independent photos before release. | Separate evaluation report and decision |

Keep the existing release unchanged during experiments. Share any matching query data only through a private channel. No training inputs belong here.

## Historical iOS252 guard comparison

Use matching experiment IDs [ios252-guard-v2](ios/ios252-guard-v2-simulator.json) and [ios252-guard-v3](ios/ios252-guard-v3-simulator.json) for Android reports. Keep the rebuilt gallery experiment separate.

| Query source | Development top 1 / 5 / 8, V2 → V3 | Legacy top 1 / 5 / 8, V2 → V3 | Reliable crops, development and legacy |
|---|---|---|---|
| Fresh iOS simulator INT8 | 234 / 307 / 316 → 233 / 307 / 316 | 35 / 57 / 63 → 36 / 57 / 63 | 197/351 and 24/79 |
| Saved Samsung SM-S918B INT8, Kotlin desktop replay | 188 / 275 / 293 → 202 / 275 / 293 | 29 / 56 / 64 → 30 / 56 / 64 | 198/351 and 23/79 |

Keep V2 on iOS pending independent validation. Within-platform paired checks found four development gains and five losses on the simulator, versus 17 gains and three losses in the Android Guard V3 handoff. Steve stayed first in both. The 351 development identifiers matched with one crop flag disagreement. Legacy and Steve identifiers differed, so assess those within each platform.

With identical BOX inputs, gallery and Swift scoring, cached Core ML INT8 queries gave 227 development first-place hits under V3 and ONNX INT8 gave 200. Compare encoder outputs on fixed inputs and replay identical vectors in Kotlin and Swift privately to isolate the remaining differences.
