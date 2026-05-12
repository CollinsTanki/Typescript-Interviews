# Typescript-Interviews
You are managing the guest list for a gala event and receive a list of names as they RSVP. However, dueto a registration bug, some names are duplicated multiple times, while others appear just once, th event manager wants the official attendes list to only include the first unique occurence of each name, sorted alphabeticallyby name. Given a list of strings representing guest names(case-sensitive), produce an alphabetically sorted list containing only the first occurence of each name (ignore all all duplicates after name's first appearance in the input). Output the result as a list of names in alphabetical order. Input : - the first line contain an integer n (1≤10000), the number of guests - The next n lines each contains a string of upto 50 alphabetic characters(a-z,A-Z), representing a guest's name. Output - print each name in the final official guest list on a seperate line, ordered alphabetically. Edge Cases: - The input may contain all unique names, all duplicates, or a mix in any order. -Names are case-sensitive( e.g, 'Alice' and 'alice') are different.
Example 1:
Input: 7
Alice 
Bob
Daniel
alice
Christine
Output: Alice
Bob 
Christine
Daniel
alice
Explanation: Each name is recorded only at the first appearance. The result is sorted alphabetically, respecting case sensitivity.

Example 2
Input: 4
Bob 
Bob 
Bob
Bob
Output: Bob

Requirements
1. Read n names (strings each upto 50 chracters, case-sensitive ) from input.
2. Ignore dplicate names after there first appearance.
3. Return the official guest list sorted alphabetically by name.
4. Each unique guest should appear only once in the output.
5. Each name should appear on its own line in the output.
6. Should complete in O(nlogn) time or better.
   Design the Program in Typescript, JavaScript  (ES6 Node js), Python. CODE ABOVE IN TYPESCRIPT.
