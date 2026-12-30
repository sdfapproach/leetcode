// https://leetcode.com/problems/kth-distinct-string-in-an-array/?envType=daily-question&envId=2026-12-30
// Kth Distinct String in an Array

/**
 * @param {string[]} arr
 * @param {number} k
 * @return {string}
 */
var kthDistinct = function(arr, k) {
    
    const count = new Map();

    for (const string of arr) {
        count.set(string, (count.get(string) || 0) + 1);
    }

    for (const string of arr) {
        if (count.get(string) === 1) {
            k--;

            if (k === 0) {
                return string;
            }
        }
    }

    return "";
};