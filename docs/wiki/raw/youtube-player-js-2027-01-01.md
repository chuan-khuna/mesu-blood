# What YouTube's player asks of a JavaScript interpreter

Measured on 2027-01-01 with deno, without permissions except reading, and with the solver `yt-dlp-ejs` 0.9.0. Player `e03ac44d`, two
variants. The solver's output was parsed again, and every function got a counter. Then it loaded the player and solved one `n`.

| | `tv-player-es6-tcl.js` | `player_ias` `base.js` |
| --- | --- | --- |
| Size | 2,705,743 bytes | 3,199,209 bytes |
| Nodes of the syntax tree, after the solver's changes | 1,011,037 of 55 kinds | 1,089,068 of 43 kinds |
| Functions | 14,937 | 16,750 |
| Functions that ran | 221 (148 of them while loading) | 242 (187) |
| Calls of functions | 1,470 | 2,568 |
| Nodes in the code that ran | 67,836 of 52 kinds | 134,020 of 43 kinds |
| Solver in deno, all steps | 800 ms | 639 ms |
| Loading / one `n` with the counters | 388 ms / 3 ms | 396 ms / 2 ms |

- **No async function and no generator ran.**
- Used in the code that ran: classes, closures, arrow functions, template and tagged template literals, destructuring, spread, `try`,
  labels, `switch`, `for-in`, `for-of`, about 100 regex literals, and the bit operators.
- Built-in objects that are named there: Object, Array, String, Math, RegExp, Number, BigInt, Symbol, Map, Set, WeakMap, WeakSet,
  Date, Error, Promise, Uint8Array, ArrayBuffer, DataView, Reflect, encodeURIComponent, decodeURIComponent. Named does not mean
  that all their methods are needed.
- The solver finds the function by the shape of the tree and calls it with a URL. It also sets empty `document`, `navigator`, `window`
  and `XMLHttpRequest`, and a `location`. Then it removes most calls at the top level of the player.
- The signature (`sig`) was not measured, only `n`.

This is one player. The next one can use something else.
