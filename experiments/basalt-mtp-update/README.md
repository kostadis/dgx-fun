# Updated Qwen4 MTP pack

Requested December 9, 2026. Stage the updated NVFP4 Basalt pack alongside the current deployed pack on Spark 1. Download only: no service, runtime, drafter, or default configuration change.

- Repository: `jesdga/Qwen4-35B-A3B-Basalt`
- Pinned revision: `4fb875b2d5464e9e0db9071a43d78f9786720b03`
- File: `Qwen4-35B-A3B-NVFP4.basalt`
- Expected SHA256: `09bc931b1a7b8e2544fcc2b9d8c567f72e778fd4b4cbad0d7c21f7a74e3d07c0`
- Spark 1 destination: `/home/kostadis/basalt-trial/mtp-update-4fb875b2/Qwen4-35B-A3B-NVFP4.basalt`
- Previous deployed pack retained at `/home/kostadis/basalt-trial/Qwen4-35B-A3B-NVFP4.basalt`.

The pinned model card states that the MTP weights carry Qwen's December 7 update; every other tensor is unchanged. DFlash2 is unchanged. Our deployed default selects DFlash2. The NVFP4 pack requires Basalt 0.7.0 or later, compatible with our installed 0.7.1; this is a documented compatibility statement, not an inference test of the new file.

Download completed and SHA256 verified on December 9, 2026. The new pack is staged, not activated.
