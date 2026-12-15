n1=int(input("Digite um numero:"))
n2=int(input("Digite outro numero:"))
s= n1+n2
m= n1*n2
sub= n1-n2
d= n1/n2
di= n1//n2
p= n1**n2
print("A soma é {}, a multiplicação é {}, \n a subtração é {} e a divisão é {:.2f}".format(s,m,sub,d), end=" ")
print("A potencia é {} e a divisão inteira é {:.3f}".format(p,di))