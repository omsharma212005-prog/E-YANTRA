import pickle 
# with open('q_table.pkl', 'wb') as f:
#     #data = pickle.load(f)
#     #print(data)
#     pickle.dump(5, f, 5);
#     # #print(data)

with open('q_table.pkl', 'rb') as f:
    data = pickle.load(f)
    data['n_states'] = 5
    print(data)
    