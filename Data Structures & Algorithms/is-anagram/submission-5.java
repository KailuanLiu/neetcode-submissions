class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) {
            return false;
        }
        Map<Character, Integer> s_count = new HashMap<>();
        for (char ch : s.toCharArray()) {
            s_count.put(ch, s_count.getOrDefault(ch, 0) + 1);
        }
        for (char ch : t.toCharArray()) {
            s_count.put(ch, s_count.getOrDefault(ch, 0) - 1);
            if (s_count.get(ch) < 0) {
                return false;
            }
        }
        return true;
    }
}
