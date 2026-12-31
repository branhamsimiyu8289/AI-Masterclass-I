# Juakali Order Board

File: `juakaliorder.html`

Displays Juakali client orders from `localStorage` (falling back to sample orders), flags large jobs (`>= 10,000 KES`) as `High` priority, and shows the total quoted amount. *(Note: update the link to `../juakaliorderform/juakaliorderform.html` if navigating between the two separated folders.)*

## Sample Output
```text
Order board:
  Client: Wanjiku Homes | Job: Sliding gate | Quote: KES 32,000 | Priority: High
  Client: Mwangi Hardware | Job: Window grills | Quote: KES 7,200 | Priority: Normal
  Client: Ochieng Shop | Job: Security door | Quote: KES 18,500 | Priority: High

Total quoted today: KES 57,700
```
