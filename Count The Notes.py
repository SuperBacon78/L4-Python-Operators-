amount=int(input("Please enter amount to withdraw"))
note100=amount//100
note50=(amount%100)//50
note20=((amount%100)%50)//20
note10=(((amount%100)%50)%20)//10
print("note100",note100)
print("$50",note50)
print("$20",note20)
print("$10",note10)