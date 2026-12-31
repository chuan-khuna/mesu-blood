# Firecrawl for this machine

This folder has a part of [firecrawl-blood](https://github.com/firecrawl/firecrawl-blood), which is Firecrawl
written in Blood. The Utils app calls its functions from its window. It starts no other program.

- **Source:** tag `v0.6.0`, commit `ef95ed56ad4974ffe068f5117b1899ce08607dd5`.
- **Licence:** AGPL-3.0, see [LICENSE](LICENSE). [licenses/](licenses) has the licences of the parts in it.
- **Changed:** on 2026-12-31, for the Utils app. The changes have the same licence.

## What is left out

- The command line: `main`, `args`, and the installer of the skills.
- Firecrawl's Cloud: `cloud`, `login`, and the part of `scrape` that sent pages there. So nothing can go to it.
- The servers: `serve`, `mcp_host` and `pkg/mcp`.
- `roots_extra`, `pkg/officetool`, `pkg/pdftool`, the benchmarks, the tools, the media and the guides.
- The tests of these parts.

## What is changed

| File | Change |
| --- | --- |
| `package.blood` | It is a library: no `entry` and no `mcp`. `caps` names what the app must allow. |
| `scrape.blood` | The part for the Cloud at the end is gone. |
| `crawl.blood` | A crawl and a map end when their task is cancelled. One message names no option of a command line. |
| `folder.blood`, `older.blood` | The messages name no options of a command line. |
| `fcb_tests.blood`, `documents_tests.blood` | Three tests of the Cloud are gone. |
| `folder_tests.blood`, `older_tests.blood` | They expect the changed messages. |

## What is new

- `for_utils.blood`: what the app needs from inside the package, and the layer `InOrder`.
- `no_cloud_tests.blood`: stand-ins, so that the other tests still build without the Cloud.

## Take a newer version

1. Copy the files of the new tag over this folder, without the parts that are left out.
2. Make the changes of the table again.
3. Write the new tag, commit and date at the top of this file.
4. Run `blood pkg lock`.
5. Run `mise run test-firecrawl` and `mise run test`.
