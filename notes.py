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
# x << k = x * 2^k

# right shift - division
# 110 >> 1 => 011  (6/2 = 3)
# x >> k = x / 2^k 

# given position is set or not ==> num & (1 << (position-1))

# check if i bit is set  -----( n >> i ) & 1 
# set bit i to 1 ----- n | (1 << i)
# clear bit i to 0 ------- n & ~(1 << i)
# toggle bit i ------- n ^ (1 << i)
# clear lowest set bit ------ n & (n-1)
# isolate lowest set bit --------- n & (-n)
# is n odd ------- n & 1
# is n a power of two -----  n > 0 && (n & (n-1)) == 0

# -5 
# 2 's complement

# 1 's complement
#   00000101   (+5)
#   11111010   (invert bits)
  
# add 1  
#   11111010
# + 00000001
# ----------
#   11111011

#   n  = 00000101
#  -n  = 11111011

#   00000101
# & 11111011
# ----------
#   00000001
# 1101(least sb or right most bit)
# 1(msb or left most bit)101


# +===========================================================
# when ever there is options in the question you can understand we can use recurssion 

