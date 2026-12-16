A71 test driver signing material
================================

A71-test.cer  self-signed X.509 certificate (CN=A71 Test Driver Signing)
A71-test.spc  Software Publisher Certificate (PKCS#7 containing A71-test.cer)
A71-test.pvk  throw-away private key, test image only
sign.sh       embeds an Authenticode SHA-256 signature in a PE driver

The Windows install has TESTSIGNING enabled in the installed BCD.  In that
mode the kernel accepts any embedded driver signature, so no Root or
TrustedPublisher store entry is needed.  The test key must never be used for
anything except this phone's test build.
