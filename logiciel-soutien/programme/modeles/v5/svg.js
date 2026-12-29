/* Lit [[svg, png], …] sur l'entrée standard et rend chaque image en 480 px. */
const sharp = require('sharp'), fs = require('fs'); (async () => { for (const [a, b] of JSON.parse(fs.readFileSync(0, 'utf8'))) await sharp(a, { density: 480 }).resize({ width: 480 }).png({ palette: true, quality: 92 }).toFile(b); })();
