//Micro:Script target example
a=5
b=5*10+(a-200)
print(b)
if (b==0) {
  print(1)
} else {
  if (b!=1) {
    print(2)
  } else {
    print(3)
}
}
list = [0, 1, 2]
print(list[1])
function add (a, b) {
  out=a+b
}
add(a,b)
print (out)
out = 0
while (true) {
  draw (out, out)
  out = out + 1
}