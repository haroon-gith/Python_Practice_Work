import pickle
# file = open('Write_data.txt','rb')
# l=pickle.load(file)
# print(l)

l = [10,20,30,40,34]
file= open('Write_data.txt','wb')
pickle.dump(l,file)
file.close()