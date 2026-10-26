# Source transfer limit · 0.37.0

26 October 2026. The source server rejected a single push containing the new retained assembly with `receive-pack request exceeds maximum size`. The unpublished source commit c483ced10c265aeb026366b2acf5be56d4b517d1 was preserved locally. Runtime checks were already complete and unchanged.

The complete original source is retained losslessly as six ordered gzip chunks of at most32MiB each. The supported Sites source helper transferred one archive chunk per source-only checkpoint from the previous remote head, keeping the production deployment unchanged. Each helper checkpoint packaged the previous runtime but was not saved or deployed. No force push, source-byte reduction, archive-member modification or audience change was used.

After all six chunks were present remotely, the complete checked0.37 source tree was restored into the transfer checkout and packaged through the supported helper. The complete final runtime archive receives independent byte/hash/extraction checks before native private deployment. Future edits should reuse the already retained source instead of uploading another full original. Check the expanded256MiB runtime budget with the existing1MiB reserve.
