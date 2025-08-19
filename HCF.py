large = int(input("Enter the larger number: "))
small = int(input("Enter the smaller number: "))
while small:
    numberstore=small
    small= large & small
    large=numberstore
print("The HCF is ", large)