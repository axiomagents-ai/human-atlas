# Lossless source storage

The original uncompressed packet is pinned by logical-manifest.json. Nineteen binary members (selected GLB and eighteen exact arrays) are stored in deterministic gzip/tar parts, each at most8MiB, to remain below repository working-memory limits. payload-index.json pins every compressed part and every original binary byte sequence. No geometry reduction, precision change, welding or repair.

read_payload.py exposes payload(name='selected-source.glb',verify_all=False), returning exact selected bytes by default or a dictionary of every verified binary member when verify_all=True. CLI: --glb writes only binary GLB to stdout; --verify checks all binary member hashes and prints a JSON summary; --out /tmp/new-palate-packet reconstructs the entire unchanged logical packet in a new folder. To rerun the retained independent checker, invoke python /tmp/new-palate-packet/check_palate.py --repo /absolute/current/repo --archive /tmp/new-palate-packet. The output directory must not exist.

The retained extractor must run with an explicit separate --out directory, not over this sealed physical packet. Physical manifest.json covers actual Git files, while logical-manifest.json preserves the original reconstructed packet identity. The user-facing runtime may ship the reconstructed selected-source.glb as one full-quality file.
