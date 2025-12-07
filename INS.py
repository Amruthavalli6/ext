# 1. XOR AND

string=input("Enter string: ")
key=42
enc=''.join(chr(ord(char)^key)for char in string)
and_val=''.join(chr(ord(char)&key)for char in string)
print("AND Encrypted string: ",repr(and_val))
print("Encrypted string: ",repr(enc))
dec=''.join(chr(ord(char)^key)for char in enc)
print("Decrypted string: ",dec)


# 2. CAESAR CIPHER

def enc(text,shift):
  result=''
  for char in text:
    if char.isalpha():
      base=ord('A') if char.isupper() else ord('a')
      result+=chr((ord(char)-base+shift)%26+base)
    else:
      result+=char
  return result
def dec(cipher,shift):
  return enc(cipher,-shift)
pt=input('enter string: ')
shift=3
cipher=enc(pt,shift)
print('Encrypted text: ',cipher)
print('Decrypted text: ',dec(cipher,shift))

# 3. PLAYFAIR 

def gen_mat(key):
  key=key.upper().replace('J','I')
  matrix,used=[],set()
  for c in key+ 'ABCDEFGHIKLMNOPQRSTUVWXYZ':
    if c not in used and c.isalpha():
      matrix.append(c)
      used.add(c)
  return [matrix[i:i+5] for i in range(0,25,5)]

def find_pos(matrix,ch):
  if ch=='J':ch='I'
  for r in range(5):
    for c in range(5):
      if matrix[r][c]==ch:
        return r,c

def prepare(text):
  text=text.upper().replace('J','I').replace(' ','')
  res,i='',0
  while i<len(text):
    a,b=text[i],text[i+1] if i+1<len(text) else 'X'
    if a==b: res+=a+'X';i+=1
    else: res+=a+b;i+=2
  if len(res)%2: res+='X'
  return res

def pf(text,key,mode='encrypt'):
  m,res=gen_mat(key),''
  step=1 if mode=='encrypt' else -1
  for i in range(0,len(text),2):
    a,b=text[i],text[i+1]
    r1,c1=find_pos(m,a); r2,c2=find_pos(m,b)
    if r1==r2:
      res+=m[r1][(c1+step)%5]+m[r2][(c2+step)%5]
    elif c1==c2:
       res+=m[(r1+step)%5][c1]+m[(r2+step)%5][c2]
    else:
      res+=m[r1][c2]+m[r2][c1]
  return res

pt=input('Enter: ')
pt_prep=prepare(pt)
key='PLAYFAIR EXAMPLE'

enc=pf(pt_prep,key,'encrypt')
dec=pf(enc,key,'decrypt')
print('Encrypted text: ',enc)
print('Decrypted text: ',dec)

# 4. HILL CIPHER

import numpy as np
def mod_inverse(a,m):
  a=a%m
  for x in range(1,m):
    if (a*x)%m==1:
      return x
  return None

def hill_enc(pt,key_mat):
  pt=pt.upper().replace(' ','')
  if len(pt)%2!=0:
    pt+='X'
  cipher=''
  for i in range(0,len(pt),2):
    pair=[ord(pt[i])-65,ord(pt[i+1])-65]
    result=np.dot(key_mat,pair)%26
    cipher+=chr(result[0]+65)+chr(result[1]+65)
  return cipher

def hill_dec(cipher,key_mat):
  det=int(round(np.linalg.det(key_mat)))
  inv_det=mod_inverse(det,26)
  if inv_det is None:
    raise ValueError('Key matrix is not invertible')

  adj=np.round(det*np.linalg.inv(key_mat)).astype(int)%26
  inv_mat=(inv_det*adj)%26

  pt=''
  for i in range(0,len(cipher),2):
    pair=[ord(cipher[i])-65,ord(cipher[i+1])-65]
    result=np.dot(inv_mat,pair)%26
    pt+=chr((result[0])+65)+chr(result[1]+65)
  return pt

key_mat=np.array([[3,3],[2,5]])
pt=input('Enter plaintext: ')
cipher=hill_enc(pt,key_mat)
print('Encrypted text: ',cipher)
print('Decrypted text: ',hill_dec(cipher,key_mat))


# 5. RAILFENCE

def rail_enc(text,key):
  text=text.replace(" ","")
  rails=['']*key
  row,step=0,1
  for ch in text:
    rails[row]+=ch
    if row==0:
      step=1
    elif row==key-1:
      step=-1
    row+=step
  return ''.join(rails)

def rail_dec(cipher,key):
  pattern,row,step=[],0,1
  for _ in cipher:
    pattern.append(row)
    if row==0:
      step=1
    elif row==key-1:
      step=-1
    row+=step

  lens=[pattern.count(r) for r in range(key)]

  rails,idx=[],0
  for ln in lens:
    rails.append(iter(cipher[idx:idx+ln]))
    idx+=ln

  result=[next(rails[r]) for r in pattern]
  return ''.join(result)

pt=input('Enter: ')
key=3
cipher=rail_enc(pt,key)
print('Encrypted text: ',cipher)
print('Decrypted text: ',rail_dec(cipher,key))


# 6. ROW-COLUMN MULTIPLE ROUNDS

def tp(text,key,decrypt=False):
  text=text.replace(" ",'')
  cols,rows=len(key),-(-len(text)//len(key))
  order=sorted(range(cols),key=lambda i:key[i])
  grid=[[' ']*cols for _ in range(rows)]
  idx=0
  if decrypt:
    for c in order:
      for r in range(rows):
        if idx<len(text):
          grid[r][c]=text[idx]
          idx+=1
    return ''.join(''.join(row) for row in grid)
  else:
    for r in range(rows):
      for c in range(cols):
        if idx<len(text):
          grid[r][c]=text[idx]
          idx+=1
    return ''.join(grid[r][c] for c in order for r in range(rows))

def mul_rounds(rounds,key,pt):
  enc=pt
  for _ in range(rounds):
    enc=tp(enc,key)
    print('Encrypted text: ',enc)
  dec=enc
  for _ in range(rounds):
    dec=tp(dec,key,True)
    print('Decrypted text: ',dec)
mul_rounds(1,'HACK','I AM ABHI')

# 7. RSA

import math
import gcd
p=int(input('Enter p:'))
q=int(input('Enter q:'))
n=p*q
phi=(p-1)*(q-1)
for i in range(2,phi):
  if math.gcd(phi,i)==1:
    e=i
    break
d=pow(e,-1,phi)
m=int(input('Enter message: '))
print(f'Public key: {e,n}')
print(f'Private key: {d,n}')
ct=pow(m,e,n)
print('Encrypted message: ',ct)
print('Decrypted message: ',pow(ct,d,n))


# 8. DIFFIE-HELLMANN

def dh(prime,prim,apr,bpr):
  apb=pow(prim,apr,prime)
  bpb=pow(prim,bpr,prime)
  ssa=pow(bpb,apr,prime)
  ssb=pow(apb,bpr,prime)
  return apb,bpb,ssa,ssb
q=int(input('Enter prime: '))
g=int(input('Enter primitive root: '))
xa=int(input('Enter private key of a: '))
xb=int(input('Enter private key of b: '))

ya,yb,sa,sb=dh(q,g,xa,xb)
print('Public key of a: ',ya)
print('Public key of b: ',yb)
if sa==sb:
  print('Shared secrets match')
else:
  print("Shared secrets don't match")


# 9. DSS

import random

def mod_inv(a, m):
    # Simple modular inverse using Python's pow
    # Works if gcd(a, m) == 1, otherwise raises ValueError
    return pow(a, -1, m)

def hash(msg, q):
    return sum((ord(c) * (i + 1)) for i, c in enumerate(msg)) % q

def sign(message, p, q, g, x):
    h = hash(message, q)
    while True:
        k = random.randint(1, q - 1)
        r = pow(g, k, p) % q
        if r == 0:
            continue
        # k_inv might not exist if q is non-prime and gcd(k, q) != 1
        try:
            k_inv = mod_inv(k, q)
        except ValueError:
            # pick another k
            continue
        s = (k_inv * (h + x * r)) % q
        if s == 0:
            continue
        return r, s

def verify(message, r, s, p, q, g, y):
    if not (0 < r < q and 0 < s < q):
        return False

    h = hash(message, q)
    # s might not be invertible if q is non-prime
    try:
        w = mod_inv(s, q)
    except ValueError:
        return False

    u1 = (h * w) % q
    u2 = (r * w) % q
    v = (pow(g, u1, p) * pow(y, u2, p) % p) % q
    return v == r

if __name__ == '__main__':
    p = int(input('Enter p: '))
    q = int(input('Enter q: '))
    g = int(input('Enter g: '))
    x = int(input('Enter private key: '))

    y = pow(g, x, p)

    message = input('Enter message: ')
    r, s = sign(message, p, q, g, x)
    print('Signature:', (r, s))

    valid = verify(message, r, s, p, q, g, y)
    print('Verification:', valid)
    if valid:
        print('Signature is valid')
    else:
        print('Signature is invalid')

    t_message = input('Enter tampered message: ')
    t_valid = verify(t_message, r, s, p, q, g, y)
    print('Verification:', t_valid)
    if t_valid:
        print('Signature is valid')
    else:
        print('Signature is invalid')


# 10. SHA-256

import struct
def rotr(x,n):
  return (x>>n)|(x<<(32-n))&0xFFFFFFFF
K = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5,
    0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3,
    0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc,
    0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7,
    0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13,
    0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3,
    0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5,
    0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208,
    0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
]
H = [
    0x6a09e667,
    0xbb67ae85,
    0x3c6ef372,
    0xa54ff53a,
    0x510e527f,
    0x9b05688c,
    0x1f83d9ab,
    0x5be0cd19,
]
def sha(message):
  if isinstance(message,str):
    message=message.encode()
  original_length=len(message)*8
  message+=b'\x80'
  while (len(message)*8)%512!=448:
    message+=b'\x00'
  message+=struct.pack('>Q',original_length)
  chunks=[message[i:i+64] for i in range(0,len(message),64)]
  h=H[:]
  for chunk in chunks:
    w=list(struct.unpack('>16L',chunk))+[0]*48
    for i in range(16,64):
      s0=rotr(w[i-15],7)^rotr(w[i-15],18)^(w[i-15]>>3)
      s1=rotr(w[i-2],17)^rotr(w[i-2],19)^(w[i-2]>>10)
      w[i]=(w[i-16]+s0+w[i-7]+s1)&0xFFFFFFFF
    a,b,c,d,e,f,g,h0=h
    for i in range(64):
      S1=rotr(e,6)^rotr(e,11)^rotr(e,25)
      ch=(e&f)^(~e&g)
      temp1=(h0+S1+ch+K[i%len(K)]+w[i])&0xFFFFFFFF
      S0=rotr(a,2)^rotr(a,13)^rotr(a,22)
      maj=(a&b)^(a&c)^(b&c)
      temp2=(S0+maj)&0xFFFFFFFF
      h0=g
      g=f
      f=e
      e=(d+temp1)&0xFFFFFFFF
      d=c
      c=b
      b=a
      a=(temp1+temp2)&0xFFFFFFFF
    h=[(h[0]+a)&0xFFFFFFFF,(h[1]+b)&0xFFFFFFFF,(h[2]+c)&0xFFFFFFFF,(h[3]+d)&0xFFFFFFFF,(h[4]+e)&0xFFFFFFFF,(h[5]+f)&0xFFFFFFFF,(h[6]+g)&0xFFFFFFFF,(h[7]+h0)&0xFFFFFFFF]
  return ''.join(f'{value:08x}' for value in h)

text=input('Enter message: ')
print('SHA-256 value: ',sha(text))


# 11. DES

def hex2bin(s):
    mp = {'0': "0000", '1': "0001", '2': "0010", '3': "0011",
          '4': "0100", '5': "0101", '6': "0110", '7': "0111",
          '8': "1000", '9': "1001", 'A': "1010", 'B': "1011",
          'C': "1100", 'D': "1101", 'E': "1110", 'F': "1111"}
    return ''.join(mp[ch] for ch in s)

def bin2hex(s):
    mp = {"0000": '0', "0001": '1', "0010": '2', "0011": '3',
          "0100": '4', "0101": '5', "0110": '6', "0111": '7',
          "1000": '8', "1001": '9', "1010": 'A', "1011": 'B',
          "1100": 'C', "1101": 'D', "1110": 'E', "1111": 'F'}
    return ''.join(mp[s[i:i+4]] for i in range(0, len(s), 4))

def permute(k, arr):
    return ''.join(k[i - 1] for i in arr)

def shift_left(k, n):
    return k[n:] + k[:n]

def xor(a, b):
    res=''
    for i,j in zip(a,b):
        if i!=j:
            res+='1'
        else:
            res+='0'
    return res

# Initial Permutation Table
initial_perm = [58, 50, 42, 34, 26, 18, 10, 2, 60, 52, 44, 36,
                28, 20, 12, 4, 62, 54, 46, 38, 30, 22, 14, 6,
                64, 56, 48, 40, 32, 24, 16, 8, 57, 49, 41, 33,
                25, 17, 9, 1, 59, 51, 43, 35, 27, 19, 11, 3,
                61, 53, 45, 37, 29, 21, 13, 5, 63, 55, 47, 39,
                31, 23, 15, 7]

# Expansion D-box Table
exp_d = [32, 1, 2, 3, 4, 5, 4, 5, 6, 7, 8, 9, 8, 9, 10, 11, 12, 13,
         12, 13, 14, 15, 16, 17, 16, 17, 18, 19, 20, 21, 20, 21,
         22, 23, 24, 25, 24, 25, 26, 27, 28, 29, 28, 29, 30, 31,
         32, 1]

# Final Permutation Table
final_perm = [40, 8, 48, 16, 56, 24, 64, 32, 39, 7, 47, 15, 55, 23,
              63, 31, 38, 6, 46, 14, 54, 22, 62, 30, 37, 5, 45, 13,
              53, 21, 61, 29, 36, 4, 44, 12, 52, 20, 60, 28, 35, 3,
              43, 11, 51, 19, 59, 27, 34, 2, 42, 10, 50, 18, 58, 26,
              33, 1, 41, 9, 49, 17, 57, 25]

# S-boxes
sbox = [
    [[14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],
     [0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],
     [4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],
     [15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13]],

    [[15,1,8,14,6,11,3,4,9,7,2,13,12,0,5,10],
     [3,13,4,7,15,2,8,14,12,0,1,10,6,9,11,5],
     [0,14,7,11,10,4,13,1,5,8,12,6,9,3,2,15],
     [13,8,10,1,3,15,4,2,11,6,7,12,0,5,14,9]],

    [[10,0,9,14,6,3,15,5,1,13,12,7,11,4,2,8],
     [13,7,0,9,3,4,6,10,2,8,5,14,12,11,15,1],
     [13,6,4,9,8,15,3,0,11,1,2,12,5,10,14,7],
     [1,10,13,0,6,9,8,7,4,15,14,3,11,5,2,12]],

    [[7,13,14,3,0,6,9,10,1,2,8,5,11,12,4,15],
     [13,8,11,5,6,15,0,3,4,7,2,12,1,10,14,9],
     [10,6,9,0,12,11,7,13,15,1,3,14,5,2,8,4],
     [3,15,0,6,10,1,13,8,9,4,5,11,12,7,2,14]],

    [[2,12,4,1,7,10,11,6,8,5,3,15,13,0,14,9],
     [14,11,2,12,4,7,13,1,5,0,15,10,3,9,8,6],
     [4,2,1,11,10,13,7,8,15,9,12,5,6,3,0,14],
     [11,8,12,7,1,14,2,13,6,15,0,9,10,4,5,3]],

    [[12,1,10,15,9,2,6,8,0,13,3,4,14,7,5,11],
     [10,15,4,2,7,12,9,5,6,1,13,14,0,11,3,8],
     [9,14,15,5,2,8,12,3,7,0,4,10,1,13,11,6],
     [4,3,2,12,9,5,15,10,11,14,1,7,6,0,8,13]],

    [[4,11,2,14,15,0,8,13,3,12,9,7,5,10,6,1],
     [13,0,11,7,4,9,1,10,14,3,5,12,2,15,8,6],
     [1,4,11,13,12,3,7,14,10,15,6,8,0,5,9,2],
     [6,11,13,8,1,4,10,7,9,5,0,15,14,2,3,12]],

    [[13,2,8,4,6,15,11,1,10,9,3,14,5,0,12,7],
     [1,15,13,8,10,3,7,4,12,5,6,11,0,14,9,2],
     [7,11,4,1,9,12,14,2,0,6,10,13,15,3,5,8],
     [2,1,14,7,4,10,8,13,15,12,9,0,3,5,6,11]]]

def generate_round_keys(key_hex):
    key = hex2bin(key_hex)
    left, right = key[:28], key[28:]
    round_keys = []
    for _ in range(1, 17):
        left, right = shift_left(left, 1), shift_left(right, 1)
        round_key = (left + right)[:48]
        round_keys.append(round_key)
    return round_keys

def feistel(right, round_key):
    right_expanded=permute(right,exp_d)
    xored=xor(right_expanded,round_key)
    sbox_out=''
    for i in range(8):
        six=xored[i*6:(i+1)*6]
        row = int(six[0] + six[5], 2)
        col = int(six[1:5], 2)
        sbox_out += format(sbox[i][row][col], '04b')
    return sbox_out

def encrypt(pt_hex,round_keys):
    pt=permute(hex2bin(pt_hex),initial_perm)
    left,right=pt[:32],pt[32:]
    for i in range(16):
        new_right=xor(left,feistel(right,round_keys[i]))
        left,right=right,new_right
    combined=right+left
    return bin2hex(permute(combined,final_perm))

def decrypt(ct_hex, round_keys):
    # Just reverse the round keys
    return encrypt(ct_hex, round_keys[::-1])

# Example usage
plaintext = "ABCDEF0123456789"
key = "133457799BBCDFF1"
round_keys = generate_round_keys(key)

ciphertext = encrypt(plaintext, round_keys)
print("Ciphertext:", ciphertext)

decrypted_text = decrypt(ciphertext, round_keys)
print("Decrypted Text:", decrypted_text)


# 12. AES

s_box=[]
for i in range(256):
    s_box.append(int(hex(i),16))
inv_sbox=[0]*256
for i in range(256):
    inv_sbox[s_box[i]]=i

def subbytes(s):
    return [s_box[x] for x in s]

def invsubbytes(s):
    return [inv_sbox[x] for x in s]

def shiftrows(s):
    return [
        s[0],s[5],s[10],s[15],
        s[4],s[9],s[14],s[3],
        s[8],s[13],s[2],s[7],
        s[12],s[1],s[6],s[11]
    ]

def invshiftrows(s):
    return [
        s[0],s[13],s[10],s[7],
        s[4],s[1],s[14],s[11],
        s[8],s[5],s[2],s[15],
        s[12],s[9],s[6],s[3]
    ]

def mixcols(s):
    return [x ^ 0xFF for x in s]

def invmixcols(s):
    return [x ^ 0xFF for x in s]   # XOR is self-inverse

def addrndkey(s,key):
    return [(s[i] ^ key[i]) for i in range(16)]

def encrypt(pt, key):
    s = list(pt.encode())
    k = list(key.encode())

    s = addrndkey(s, k)

    for _ in range(9):
        s = subbytes(s)
        s = shiftrows(s)
        s = mixcols(s)
        s = addrndkey(s, k)

    s = subbytes(s)
    s = shiftrows(s)
    s = addrndkey(s, k)

    return ''.join(f'{x:02x}' for x in s)
def decrypt(ct, key):
    s = list(bytes.fromhex(ct))
    k = list(key.encode())

    s = addrndkey(s, k)

    for _ in range(9):
        s = invshiftrows(s)
        s = invsubbytes(s)
        s = addrndkey(s, k)
        s = invmixcols(s)

    s = invshiftrows(s)
    s = invsubbytes(s)
    s = addrndkey(s, k)

    return bytes(s).decode()
pt="abcdefghij12mnop"
key="1234567890abcdef"
ct=encrypt(pt,key)
print(ct)
dt=decrypt(ct,key)
print(dt)

# 13. OPENSSL

# 1. sudo apt update
     sudo apt install openssl

# 2. openssl genpkey -algorithm RSA -out private.key -pkeyopt rsa_keygen_bits:2048

# 3. openssl req -new -key private.key -out request.csr

# 4. openssl x509 -req -in request.csr -signkey private.key -out certificate.crt -days 365

# 5. openssl pkcs12 -export -out bundle.p12 -inkey private.key -in certificate.crt


# 6. openssl x509 -in certificate.crt -text -noout


# 7. openssl s_client -connect example.com:443


#14. SNORT

  1. sudo mkdir -p /etc/snort/rules

  2. sudo touch /etc/snort/rules/local.rules

  3. sudo nano /etc/snort/rules/local.rules

  #Paste this in that
  alert icmp any any -> any any (msg:"Ping detected"; sid:1000001;)

  4. sudo snort -A console -q -c /etc/snort/snort.conf -i lo

  #open another terminal
  5. ping localhost

  #See in the first terminal it will be detected








