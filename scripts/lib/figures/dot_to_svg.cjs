// Draws a Graphviz dot file as SVG with the viz.js that the DBML renderer installs.
// Usage: node dot_to_svg.cjs <folder of the renderer's node_modules> <input.dot> <output.svg>
const fs = require("fs");
const render = require(process.argv[2] + "/@aduh95/viz.js/dist/render_sync.cjs");
fs.writeFileSync(process.argv[4], render(fs.readFileSync(process.argv[3], "utf8"), { engine: "dot", format: "svg" }));
