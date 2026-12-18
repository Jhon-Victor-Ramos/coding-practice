class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        a = []
        for i in range(1, n+1):
            if i%3==0 and i%5==0:
                a.append("FizzBuzz")
            elif i%3==0:
                a.append("Fizz")
            elif i%5==0:
                a.append("Buzz")
            else:
                a.append(str(i))
        return a


"""
# VERSÃO MAIS ESCALÁVEL DO CÓDIGO:
class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        answer = list()
        for i in range(1, n+1):
            text = ''
            if i % 3 == 0:
                text += "Fizz"
            if i % 5 == 0:
                text += "Buzz"
            if not text:
                answer.append(str(i))
            else:
                answer.append(text)
        return answer
"""