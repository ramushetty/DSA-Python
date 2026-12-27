# if index asked in the output you can not sort it 
# if index is not asked only elements are asked we can sort it and apply two pointer


# ===========================  bit manipulation  ======================================================================

# when we do & operation with any number and 1 
# we can find even or odd 
# example 12&1 
# 1100
# 0001
# 0000
# 13
# 1101 & 0001 = 0001
# 
#  
# to convert into binary representation 
# identify last bit and remove last bit  (last bit can be identified by & 1 and to remove last bit we can use /2 )
# 11 - 1011
# 11 & 1 => 1 -------
# 11/2 => 5 
# 5 &1 => 1 -----------
# 5 /2 = 2 
# 2 & 1 = 0 ------------
# 2/2 => 1
# 1 &1 = 1  -----------

# shift operators
# left shift --- shift to left (multiplication)
# 110  << 1  => 1100  (6*2 = 12) 

# right shift - division
# 110 >> 1 => 011  (6/2 = 3)

# given position is set or not ==> num & (1 << (position-1))