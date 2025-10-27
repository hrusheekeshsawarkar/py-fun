class Calculator:
    def __init__(self):
        # Multi-language number mappings
        self.number_words = {
            # English
            'zero': 0, 'one': 1, 'two': 2, 'three': 3, 'four': 4,
            'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9,
            # German
            'null': 0, 'eins': 1, 'zwei': 2, 'drei': 3, 'vier': 4,
            'fünf': 5, 'sechs': 6, 'sieben': 7, 'acht': 8, 'neun': 9,
            # Spanish
            'cero': 0, 'uno': 1, 'dos': 2, 'tres': 3, 'cuatro': 4,
            'cinco': 5, 'seis': 6, 'siete': 7, 'ocho': 8, 'nueve': 9,
            # Russian (Cyrillic)
            'ноль': 0, 'один': 1, 'два': 2, 'три': 3, 'четыре': 4,
            'пять': 5, 'шесть': 6, 'семь': 7, 'восемь': 8, 'девять': 9,
            # Chinese
            '零': 0, '一': 1, '二': 2, '三': 3, '四': 4,
            '五': 5, '六': 6, '七': 7, '八': 8, '九': 9,
        }
        
        # Roman numeral mappings
        self.roman_numerals = {
            'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000
        }

    def _parse_number(self, value):
        """Parse a number from various formats: int, string, word, or Roman numeral"""
        if isinstance(value, (int, float)):
            return float(value)
        
        if isinstance(value, str):
            value = value.strip()
            
            # Try direct float conversion first
            try:
                return float(value)
            except ValueError:
                pass
            
            # Try word-to-number conversion
            if value.lower() in self.number_words:
                return float(self.number_words[value.lower()])
            
            # Try Roman numeral conversion
            if self._is_roman_numeral(value):
                return float(self._roman_to_int(value))
        
        raise ValueError(f"Cannot parse number: {value}")

    def _is_roman_numeral(self, s):
        """Check if string is a valid Roman numeral"""
        return all(c in self.roman_numerals for c in s.upper())

    def _roman_to_int(self, roman):
        """Convert Roman numeral to integer"""
        roman = roman.upper()
        total = 0
        prev_value = 0
        
        for char in reversed(roman):
            value = self.roman_numerals[char]
            if value < prev_value:
                total -= value
            else:
                total += value
            prev_value = value
        
        return total

    def _prime_factors(self, n):
        """Find prime factors of n"""
        if n < 2:
            return []
        
        factors = []
        d = 2
        
        while d * d <= n:
            while n % d == 0:
                factors.append(d)
                n //= d
            d += 1
        
        if n > 1:
            factors.append(n)
        
        return factors

    def _to_int_if_whole(self, value):
        """Convert float to int if it's a whole number, otherwise return float"""
        if isinstance(value, float) and value.is_integer():
            return int(value)
        return value

    def add(self, a, b):
        result = self._parse_number(a) + self._parse_number(b)
        return self._to_int_if_whole(result)

    def sub(self, a, b):
        result = self._parse_number(a) - self._parse_number(b)
        return self._to_int_if_whole(result)

    def mul(self, a, b):
        result = self._parse_number(a) * self._parse_number(b)
        return self._to_int_if_whole(result)

    def div(self, a, b):
        result = self._parse_number(a) / self._parse_number(b)
        return self._to_int_if_whole(result)

    def factorize(self, n):
        """Return prime factors of n"""
        factors = self._prime_factors(self._parse_number(n))
        return [self._to_int_if_whole(factor) for factor in factors]