class MultiTapeTuringMachine:
    def __init__(self, m, n):
        self.tape1 = list('1' * m + '#')
        self.tape2 = list('1' * n + 'B')
        self.tape3 = ['B'] * (m * n + 1)
        
        self.head1 = 0
        self.head2 = 0
        self.head3 = 0
        
        self.state = 'START'

    def run(self):
        print(f"Input: m={self.tape1.count('1')}, n={self.tape2.count('1')}")
        
        while self.state != 'HALT':
            s1 = self.tape1[self.head1] if self.head1 < len(self.tape1) else 'B'
            
            if self.state == 'START':
                if s1 == '1':
                    self.tape1[self.head1] = 'X'
                    self.state = 'COPY_N'
                elif s1 == '#':
                    self.state = 'HALT'

            elif self.state == 'COPY_N':
                s2 = self.tape2[self.head2]
                if s2 == '1':
                    self.tape3[self.head3] = '1'
                    self.head3 += 1
                    self.head2 += 1
                elif s2 == 'B':
                    self.head2 = 0
                    self.state = 'NEXT_M'

            elif self.state == 'NEXT_M':
                self.head1 += 1
                self.state = 'START'

        result = "".join([s for s in self.tape3 if s == '1'])
        return result

m_val = 2
n_val = 3
tm = MultiTapeTuringMachine(m_val, n_val)
output = tm.run()

print("-" * 20)
print(f"HASIL AKHIR (UNARY): {output}")
print(f"PANJANG OUTPUT: {len(output)}")