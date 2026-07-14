# a = [10, 20, 30, 40, 50, 60, 70]
# remove = [20, 40, 60]
# # res = []
# # for val in a:
# #     if val not in remove:
# #         res.append(val)
# # print(res)
#
# res = [i for i in a if i not in remove]
# print(res)
age = 25
score = 750
ac_bal=3000
MAB=5000
if age >=18:
    print("Age Criteria passed")
    if score >=700:
        print("score Criteria passed")
        if ac_bal >=MAB:
         print("Eligible for loan")
        else:
         print("Not Eligible for loan")
    else:
     print("score Criteria Failed")
else:
 print("Age criteria is failed")