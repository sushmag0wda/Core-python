
# C3 linearization algorithm/method resolution order(mro)
#1
class A:
    def disA(self):
        print("inside A")
a=A()
a.disA()
print(A.mro)

#2)
class A:
    def disA(self):
        print("inside A")
class B(A):
    def disB(self):
        print("inside B")
b=B()
b.disB()
b.disA()
print(B.mro())

#3
class A:
    def disA(self):
        print("inside A")
class B:
    def disB(self):
        print("inside B")
class C(A,B):
    def disC(self):
        print("inside C")
c1=C()
c1.disC()
c1.disA()
c1.disB()
print(C.mro())

#note:
'''
- the super most class in python is class object and it is also called as ultimate base class 
- we will use the concept called c3 linearization algorithm to find in which order the pvm will search for the methods when the child class has multiple parent class
'''
#calculation of MRO using C3 linearization algorithm
#formula for calculating MRO of a class
#MRO(C) = C + C3algo(MRO(P1), MRO(P2), P1, P2) 

'''

Hierarchy Diagram
        O
        │
        A
   ┌────┼────┐
   │    │    │
   B    C    D
    \  / \  /
     E     F
      \   /
        G
2. Base MROs
MRO(A) = A O

MRO(B) = B A O
MRO(C) = C A O
MRO(D) = D A O

MRO(E) = E B C A O
MRO(F) = F C D A O
3. Calculation of MRO(G)
MRO(G) = G + C3algo(MRO(E), MRO(F), E, F)

MRO(G) = G + C3algo(EBCAO, FCDAO, EF) #E is the first head which is not present in the tail of any other list
G E + C3algo(BCAO, FCDAO, F) #F is the first head which is not present in the tail of any other list
G E B + C3algo(CAO, FCDAO, F) #C is the first head which is not present in the tail of any other list
G E B F + C3algo(CAO, CDAO) #C is the first head which is not present in the tail of any other list
G E B F C + C3algo(AO, DAO) #A is the first head but it is present in the tail of DAO so we cannot select A so we will check for the next head which is d so we add D to the MRO list
G E B F C D + C3algo(AO, AO) #A is the first head which is not present in the tail of any other list
G E B F C D A + C3algo(O, O) #O is the first head which is not present in the tail of any other list

4. Final Result
MRO(G) = G E B F C D A O
'''



#example 2 of MRO
'''
                    O
                    │
                    Z
                    |
        ┌────────┼────────┬────────┐
        K1       K2       K3       K4
      ┌──┴──┐  ┌──┴──┐  ┌──┴──┐  ┌──┴──┐
      M1   M2  M1   M3  M3   M4  M4   M5
        \   /      \   /      \   /
         Y1         Y2          Y3
          \        /  \        /
           \      /    \      /
             \ X1/      \ X2/
                \        /
                  \    /
                    K

#Base MROs
MRO(O) = O

MRO(Z) = ZO

MRO(K1) = K1ZO
MRO(K2) = K2ZO
MRO(K3) = K3ZO
MRO(K4) = K4ZO

3. MRO of M Classes
MRO(M1)
M1(K1,K2)

MRO(M1) = M1 + C3(MRO(K1),MRO(K2),K1,K2)

        = M1 + C3(K1ZO , K2ZO , K1,K2)

        = M1K1 + C3(ZO , K2ZO , K2)

= M1K1K2 + C3(ZO , ZO)

MRO(M1) = M1K1K2ZO
MRO(M2)
M2(K1,K2)

MRO(M2) = M2 + C3(K1ZO , K2ZO , K1,K2)

        = M2K1 + C3(ZO , K2ZO , K2)

        = M2K1K2 + C3(ZO , ZO)

MRO(M2) = M2K1K2ZO
MRO(M3)
M3(K2,K3)

MRO(M3) = M3 + C3(K2ZO , K3ZO , K2,K3)

        = M3K2 + C3(ZO , K3ZO , K3)

        = M3K2K3 + C3(ZO , ZO)

MRO(M3) = M3K2K3ZO
MRO(M4)
M4(K3,K4)

MRO(M4) = M4 + C3(K3ZO , K4ZO , K3,K4)

        = M4K3 + C3(ZO , K4ZO , K4)

        = M4K3K4 + C3(ZO , ZO)

MRO(M4) = M4K3K4ZO
MRO(M5)
M5(K4)

MRO(M5) = M5 + C3(K4ZO , K4)

= M5K4ZO

4. MRO of Y Classes
MRO(Y1)
Y1(M1,M2)

MRO(Y1) = Y1 + C3(M1K1K2ZO , M2K1K2ZO , M1,M2)

        = Y1M1 + C3(K1K2ZO , M2K1K2ZO , M2)

        = Y1M1M2 + C3(K1K2ZO , K1K2ZO)

        = Y1M1M2K1K2 + C3(ZO , ZO)

MRO(Y1) = Y1M1M2K1K2ZO

MRO(Y2)
Y2(M2,M3)

MRO(Y2) = Y2 + C3(M2K1K2ZO , M3K2K3ZO , M2,M3)

        = Y2M2 + C3(K1K2ZO , M3K2K3ZO , M3)

        = Y2M2K1 + C3(K2ZO , M3K2K3ZO , M3)

        = Y2M2K1M3 + C3(K2ZO , K2K3ZO)

        = Y2M2K1M3K2 + C3(ZO , K3ZO)

        = Y2M2K1M3K2K3 + C3(ZO , ZO)

MRO(Y2) = Y2M2K1M3K2K3ZO

MRO(Y3)
Y3(M3,M5)

MRO(Y3) = Y3 + C3(M3K2K3ZO , M5K4ZO , M3,M5)

    = Y3M3 + C3(K2K3ZO , M5K4ZO , M5)

    = Y3M3M5 + C3(K2K3ZO , K4ZO)

    = Y3M3M5K2 + C3(K3ZO , K4ZO)

    = Y3M3M5K2K3 + C3(ZO , K4ZO)

    = Y3M3M5K2K3K4 + C3(ZO , ZO)

MRO(Y3) = Y3M3M5K2K3K4ZO

5. MRO of X Classes
MRO(X1)
X1(Y1,Y2)

MRO(X1) =
X1 + C3(Y1M1M2K1K2ZO , Y2M2K1M3K2K3ZO , Y1,Y2)

= X1Y1 + C3(M1M2K1K2ZO , Y2M2K1M3K2K3ZO , Y2)
= X1Y1M1 + C3(M2K1K2ZO , Y2M2K1M3K2K3ZO , Y2)
= X1Y1M1M2 + C3(K1K2ZO , Y2M2K1M3K2K3ZO , Y2)
= X1Y1M1M2K1 + C3(K2ZO , Y2M2K1M3K2K3ZO , Y2)
= X1Y1M1M2K1M3 + C3(K2ZO , K2K3ZO , Y2)
= X1Y1M1M2K1M3K2 + C3(ZO , K3ZO , Y2)
= X1Y1M1M2K1M3K2K3 + C3(ZO , ZO , Y2)
= X1Y1M1M2K1M3K2K3ZO 
MRO(X2)

X2(Y2,Y3)

MRO(X2) =
X2 + C3(Y2M2K1M3K2K3ZO , Y3M3M5K2K3K4ZO , Y2,Y3)

= X2Y2 + C3(M2K1M3K2K3ZO , Y3M3M5K2K3K4ZO , Y3)
= X2Y2M2 + C3(K1M3K2K3ZO , Y3M3M5K2K3K4ZO , Y3)
= X2Y2M2K1 + C3(M3K2K3ZO , Y3M3M5K2K3K4ZO , Y3)
= X2Y2M2K1M3 + C3(K2K3ZO , Y3M3M5K2K3K4ZO , Y3)
= X2Y2M2K1M3K2 + C3(K3ZO , Y3M3M5K2K3K4ZO , Y3)
= X2Y2M2K1M3K2K3 + C3(ZO , Y3M3M5K2K3K4ZO , Y3)
= X2Y2M2K1M3K2K3M5 + C3(ZO , K4ZO , Y3)
= X2Y2M2K1M3K2K3M5K4 + C3(ZO , ZO , Y3)
= X2Y2M2K1M3K2K3M5K4ZO 

6. Final Calculation
MRO(K)
K(X1,X2)

MRO(K) =
K + C3(MRO(X1),MRO(X2),X1,X2)

K + C3(X1Y1M1M2K1M3K2K3ZO , X2Y2M2K1M3K2K3M5K4ZO , X1,X2)
KX1 + C3(Y1M1M2K1M3K2K3ZO , X2Y2M2K1M3K2K3M5K4ZO , X2)
KX1X2 + C3(Y1M1M2K1M3K2K3ZO , Y2M2K1M3K2K3M5K4ZO , )
KX1X2Y1 + C3(M1M2K1M3K2K3ZO , Y2M2K1M3K2K3M5K4ZO , Y2)
KX1X2Y1M1 + C3(M2K1M3K2K3ZO , Y2M2K1M3K2K3M5K4ZO , Y2)
KX1X2Y1M1M2 + C3(K1M3K2K3ZO , Y2M2K1M3K2K3M5K4ZO , Y2)
KX1X2Y1M1M2K1 + C3(M3K2K3ZO , Y2M2K1M3K2K3M5K4ZO , Y2)
KX1X2Y1M1M2K1M3 + C3(K2K3ZO , Y2M2K1M3K2K3M5K4ZO , Y2)
KX1X2Y1M1M2K1M3K2 + C3(ZO , Y2M2K1M3K2K3M5K4ZO , Y2)
KX1X2Y1M1M2K1M3K2K3 + C3(ZO , Y2M2K1M3K2K3M5K4ZO , Y2)
KX1X2Y1M1M2K1M3K2K3M5 + C3(ZO , K4ZO , Y2)
KX1X2Y1M1M2K1M3K2K3M5K4 + C3(ZO , ZO , Y2)
KX1X2Y1M1M2K1M3K2K3M5K4ZO

7. Final Answer
MRO(K)
K X1 X2 Y1 M1 M2 K1 M3 K2 K3 ZO Y2 M2 K1 M3 K2 K3 M5 K4 ZO
'''