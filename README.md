# RPT Advanced shipped defaults

The architecture-independent `rpt-advanced-defaults` package installs
`/usr/share/rpt-advanced/factory-defaults-v1.json`. This is the catalog for
new sites, explicit resets, and new port and member presets. It contains
no site-specific configuration, credentials, equipment assignments, service
hooks, or maintainer scripts. Changing or removing the package does not
change the accepted controller configuration or restart any service. The
controller reads the current catalog on the next relevant operation.

Edit `defaults/factory-defaults-v1.json` and open a pull request. After the
quality gate passes and the change is merged, tag the validated revision
with the next `vMAJOR.MINOR.PATCH` version. The release workflow builds only
the defaults package, publishes checksums and corresponding source, and can
refresh the project’s signed APT index. It does not rebuild the controller.

To build locally, run `bash build-package.sh 1.0.0-1 /path/to/output`.
On Debian 13, run `bash tests/package-smoke.sh` to exercise install,
upgrade, purge, and reinstall against a disposable package database.

After first transitioning to a compatible controller release, a normal APT
upgrade can select a newer compatible defaults package without upgrading
the controller itself. If the site requires a specific catalog version, use
a normal APT version selection or pin.
