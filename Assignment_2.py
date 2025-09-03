# Assignment_2.py
def main():
    packaged_hotdogs = 10
    packaged_buns = 8
    num_people = int(input("Enter the number of people at the cookout: "))
    hotdogs_per_person = int(input("Enter the number of hot dogs each person will be get: "))
    total_hotdogs = num_people * hotdogs_per_person
    hotdog_packages = (total_hotdogs / packaged_hotdogs)
    print("Minimum packages of hot dogs needed: ", hotdog_packages)
    bun_packages = (total_hotdogs / packaged_buns)
    print("Minimum number of packages of hot dog buns needed: ", bun_packages)
    leftover_hotdogs = (hotdog_packages * packaged_hotdogs) - total_hotdogs
    print("Number of hot dogs left over: ", leftover_hotdogs)
    leftover_buns = (bun_packages * packaged_buns) - total_hotdogs
    print("Number of hot dog buns left over: ", leftover_buns)
main()
    


# -- NOTES --
# Assume hot dogs come in packages of 10, 
# and hot dog buns come in packages of 8. 
# Write a Python program that calculates the number of packages of hot dogs and the number of packages of hot dog buns needed for a cookout, with the minimum amount of leftovers. 
# The program should ask the user for the number of people attending the cookout and the number of hot dogs each person will be given,
# The program should display the following details:

# - The minimum number of packages of hot dogs required
# - The minimum number of packages of hot dog buns required
# - The number of hot dogs that will be left over
# - The number of hot dog buns that will be left over