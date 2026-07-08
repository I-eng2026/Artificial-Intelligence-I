# 111: Aye, eye, I

def wordomino(state, words):
    word_set = set(w for w in words if len(w) == 4)
    
    def get_trigrams(s):
        trigrams = set()
        for i in range(len(s) - 2):
            trigrams.add(s[i:i+3])
        return trigrams
    
    def solve(state, used_trigrams):
        for c in 'abcdefghijklmnopqrstuvwxyz':
            new_state = state + c
            
            if len(new_state) < 4:
                continue
            last4 = new_state[-4:]
            if last4 not in word_set:
                continue
            
            new_trigram = new_state[-3:]
            if new_trigram in used_trigrams:
                continue
            
            # Legal move - check if opponent loses
            new_used = used_trigrams | {new_trigram}
            result = solve(new_state, new_used)
            if result is None:
                return c
        
        return None
    
    return solve(state, get_trigrams(state))



