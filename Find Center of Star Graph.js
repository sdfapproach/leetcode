// https://leetcode.com/problems/find-center-of-star-graph/?envType=daily-question&envId=2026-12-31
// Find Center of Star Graph

/**
 * @param {number[][]} edges
 * @return {number}
 */
var findCenter = function(edges) {
    
    if(edges[0][0] == edges[1][0]) return edges[1][0];
    else if (edges[0][0] == edges[1][1]) return edges[1][1];
    else if(edges[0][1] == edges[1][0]) return edges[1][0];
    else if(edges[0][1] == edges[1][1]) return edges[1][1];

};