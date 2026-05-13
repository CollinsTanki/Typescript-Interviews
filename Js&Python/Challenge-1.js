// Read input
const fs = require("fs");

const input = fs.readFileSync(0, "utf8").trim().split("\n");

const n = Number(input[0]);

// Set to track seen names
const seen = new Set();

// Array for unique names
const uniqueNames = [];

// Process names
for (let i = 1; i <= n; i++) {
    const name = input[i].trim();

    // Add only first occurrence
    if (!seen.has(name)) {
        seen.add(name);
        uniqueNames.push(name);
    }
}

// Sort alphabetically (case-sensitive)
uniqueNames.sort();

// Print result
console.log(uniqueNames.join("\n"));