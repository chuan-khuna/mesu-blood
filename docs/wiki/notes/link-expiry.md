# Links to media end

The addresses that sites give for their files hold a signature and an end. After minutes or hours they answer 403.

- **Keep the request, not the address.** A waiting or paused item stores site, id and the chosen format. The address is found
  again just before the download.
- **Renew in the middle.** After a 403, extract again, take the same format, and go on at the same byte. cobalt calls it a
  transplant. It does so only after three good chunks, so that a link that never worked does not loop.
- **On YouTube a new address is not enough.** Some visitor ids are limited, and then only [a new id helps](youtube-reliability.md).
- **The same format is a must.** Bytes of another quality do not fit. Compare the id of the format and the total size.
- **Some addresses belong to one network address or one set of headers.** Keep the headers with the address.
- **Extract late.** In a long queue, addresses that were found at the start are dead at the end.

For the [queue](download-queue.md) this means that "try again" always starts with the extractor and not with the old address.
It fits [downloads that go on](resumable-downloads.md): the part stays, only the source changes.
