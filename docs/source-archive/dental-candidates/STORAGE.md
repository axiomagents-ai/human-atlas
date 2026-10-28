# Lossless source storage

The original19-member logical packet remains byte-identical. logical-manifest.json pins its exact original files; SHA256f42b60884fbfaf334256c43236b04e5148d6be22b10bff7d03412a762718b1e5. Thirteen binary members are stored in deterministic gzip/tar parts of at most8MiB to satisfy repository working-memory limits. payload-index.json pins compressed chunks and every original file. No geometry or array reduction occurs.

From the repository root: python scripts/read-dental-glb.py --verify checks every logical payload. To run the unchanged original independent checker: python scripts/read-dental-glb.py --out /tmp/new-dental-packet; then python /tmp/new-dental-packet/check_dental.py --repo /absolute/current/repository --archive /tmp/new-dental-packet. The output folder must not exist. Run the retained extractor only with an explicit separate --out directory, not over this sealed physical packet.

The builder reconstructs the exact60,406,864-byte GLB, shipped as one normal file in the userZIP. Physical manifest.json covers actual Git files; logical-manifest.json covers the unchanged original packet.
