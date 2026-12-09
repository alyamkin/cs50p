# def meow(n:int):
#   for _ in range(n):
#     print("meow")
# number:int = int(input("Number: "))
# meow(number)


# def meow(n:int) -> str:
#   return "meow\n" * n

# number:int = int(input("Number: "))

# meows: str = meow(number)
# print(meows, end="")


import argparse

def meow(n:int) -> str:
  return "meow\n" * n

parser = argparse.ArgumentParser()
parser.add_argument("-n")
args = parser.parse_args()

number:int = int(args.n)
meows: str = meow(number)
print(meows, end="")