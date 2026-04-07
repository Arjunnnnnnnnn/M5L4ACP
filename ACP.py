class reverse:
    def __init__(self, s=None):
        if s:
            self.s = s

    def rev(self):
        for i in self.s[::-1]:
            print(i, end=' ')

x=input("Enter a sentence: ")
sent=reverse(x.split())
sent.rev()