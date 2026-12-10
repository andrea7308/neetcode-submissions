class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        if (s.length() == 1) {
            return 1;
        }

        int start = 0, end = 0, res = 0;
        unordered_set<char> charSet;

        while (end != s.length()) {
            if (charSet.find(s[end]) != charSet.end()) {
                charSet.erase(s[start]);
                ++start;
            } else {
                charSet.insert(s[end]);
                res = max(res, end - start + 1);
                ++end;
            }
        }
        return res;
    }
};