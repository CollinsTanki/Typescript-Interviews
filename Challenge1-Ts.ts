import * as fs from "fs";

// Read input
const input: string[] = fs.readFileSync(0, "utf8").trim().split("\n");

const n: number = Number(input[0]);

// Set to track seen names
const seen: Set<string> = new Set();

// Array to store unique names
const uniqueNames: string[] = [];

// Process names
for (let i = 1; i <= n; i++) {
    const name: string = input[i].trim();

    // Add only first occurrence
    if (!seen.has(name)) {
        seen.add(name);
        uniqueNames.push(name);
    }
}

// Sort alphabetically
uniqueNames.sort();

// Output result
console.log(uniqueNames.join("\n"));