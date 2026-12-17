#Q2
distance = float(input('Enter distance: '))
if distance < 200:
    print('Ticket Price: €',distance * 0.5)
else:
    print('Ticket Price: €',( distance * 0.5 ) + 0.45 )