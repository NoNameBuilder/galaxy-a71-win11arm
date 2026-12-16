A71 test driver signing material
================================

A71-test.cer  self-signed X.509 certificate (CN=A71 Test Driver Signing)
A71-test.spc  Software Publisher Certificate (PKCS#7 containing A71-test.cer)
A71-test.pvk  throw-away private key, test image only
sign.sh       embeds an Authenticode SHA-256 signature in a PE driver

Each driver build also runs scripts/a71-catalog.py, which creates a
deterministic v2 SHA-256 catalog (A71Touch.cat, A71Guard.cat) containing the
INF and SYS hashes and signs it with the same test key.  Wine cannot run the
WDK makecat.exe/Inf2Cat catalog generator, so the catalog DER/CMS is written
directly; its CMS signature is verified by H22/H36/H24/H26.

The Windows install has TESTSIGNING enabled in the installed BCD.  The test
certificate is not added to the target Root or TrustedPublisher stores, so
install.cmd keeps /ForceUnsigned for the touch package and registers the
guard as a service directly.  The test key must never be used for anything
except this phone's test build.  Windows runtime acceptance of the catalog is
NOT-EVIDENCED until the phone is flashed and booted.
