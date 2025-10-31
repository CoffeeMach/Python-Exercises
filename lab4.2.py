def form_triangle():
  a = int(input("Enter first side: "))
  b = int(input("Enter second side: "))
  c = int(input("Enter third side: "))
  
  return a, b, c



def is_triangle(a, b, c):
  if a + b > c and a + c > b and b + c > a:
    return "YES"

  else:
    return "NO"

a, b, c = form_triangle()
result = is_triangle(a, b, c)

print(result)