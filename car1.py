import sys
if len(sys.argv) == 5:
   
    carnumber = sys.argv[1]
    ownername = sys.argv[2]
    vehicaltype = sys.argv[3]
    RCexipryyear = sys.argv[4]
else:
    carnumber = 2014
    ownername = "pallavi"  
    vehicaltype = "BMV"   
    RCexipryyear = 2026

print("---vehical registration information---")
print("carnumber:", carnumber)
print("ownername:", ownername)
print("vehicaltype:", vehicaltype)
print("RCexipryyear:", RCexipryyear)
