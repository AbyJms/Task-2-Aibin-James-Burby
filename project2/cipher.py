def encrypt(text, shift):
  str = ""
  for x in text:
    if x.isupper():
      n = ord(x)
      n = ((n-65)+shift)%26
      r = chr(n+65)
      str+= r
    elif x.islower():
      n = ord(x)
      n = ((n-97)+shift)%26
      r = chr(n+97)
      str+= r
    elif x.isdigit():
      n = ord(x)
      n = ((n-ord('0'))+shift)%10
      r = chr(n+ord('0'))
      str+= r
    else:
      str+=x
  # print(str)
  return str
    
def decrypt(text, shift):
  str = ""
  for x in text:
    if x.isupper():
      n = ord(x)
      n = ((n-65)-shift)%26
      r = chr(n+65)
      str+= r
    elif x.islower():
      n = ord(x)
      n = ((n-97)-shift)%26
      r = chr(n+97)
      str+= r
    elif x.isdigit():
      n = ord(x)
      n = ((n-ord('0'))-shift)%10
      r = chr(n+ord('0'))
      str+= r
    else:
      str+=x
  # print(str)
  return str

# ans = encrypt("Hello World!1234567890", 3)
# decrypt(ans, 3)