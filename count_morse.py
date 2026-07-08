# 120: Count the permosetations

def count_morse(message, letters):
    # Morse code table
    morse = {
        'a': '.-', 'b': '-...', 'c': '-.-.', 'd': '-..', 'e': '.',
        'f': '..-.', 'g': '--.', 'h': '....', 'i': '..', 'j': '.---',
        'k': '-.-', 'l': '.-..', 'm': '--', 'n': '-.', 'o': '---',
        'p': '.--.', 'q': '--.-', 'r': '.-.', 's': '...', 't': '-',
        'u': '..-', 'v': '...-', 'w': '.--', 'x': '-..-', 'y': '-.--',
        'z': '--..', '0': '-----', '1': '.----', '2': '..---',
        '3': '...--', '4': '....-', '5': '.....', '6': '-....',
        '7': '--...', '8': '---..', '9': '----.'
    }
    
    # Get morse codes for available letters
    available = {ch: morse[ch] for ch in letters}
    
    # For each position in the message, try each unused letter
    # and see if its morse code matches starting at that position
    
    def solve(pos, remaining):
        if pos == len(message):
            if not remaining:
                return 1
            return 0
        
        if not remaining:
            return 0
        
        count = 0
        for ch in remaining:
            code = available[ch]
            end = pos + len(code)
            if end <= len(message) and message[pos:end] == code:
                new_remaining = remaining - {ch}
                count += solve(end, new_remaining)
        
        return count
    
    return solve(0, frozenset(letters))


