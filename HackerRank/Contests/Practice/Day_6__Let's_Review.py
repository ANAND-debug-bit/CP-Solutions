# # Enter your code here. Read input from STDIN. Print output to STDOUT
# T = int(input())
# S = input()
# A = input()
# # B = input()
# k = ""
# d = ""
# e = ""
# f= ""
# # g = ""
# # h= ""
# for i in range(0, len(S)):
#     if i % 2 == 0:
#         k += S[i]
#     else:
#         d += S[i]
# print(k, d)

# for i in range(0, len(A)):
#     if i % 2 == 0:
#         e += A[i]
#     else:
#         f += A[i]
# print(e, f)

# # for i in range(0, len(B)):
# #     if i % 2 == 0:
# #         g += B[i]
# #     else:
# #         h += B[i]
# # print(g, h)

T = int(input())
for _ in range(T):
    S = input()
    k = ""
    d = ""
    for i in range(len(S)):
        if i % 2 == 0:
            k += S[i]
        else:
            d += S[i]
    print(k, d)


        
