value-invest:
=============

As a value investor, identify, study, determine MOS price of companies per share. 
Track them with hoildings details of when and how many were bought/sold 
All these are human effort.

Challenging part is not having time to track price swings on a daily basis, hence, opportunities are missed.

Solution is to automate with a machine learning model!
Responsibility of the machine learning model is to determine the action given all data is fed as features


Use Cases Explained:
1. Do nothing (amazing!)
2. Buy
3. Buy more because fundamentals are strong but price going down
4. Trim to reduce average cost by selling highly paid ones when there is an opportunity
5. Sell

Describe the data:
1. Circle of competence
    Symbol  type        Date-studied    MOS-price    
    AA      Cyclic      jan 1, 2023     $40.00


2. Trades 

    Symbol  Action  Price   Qty     Date
    AA      buy     $40.08  10      Mar 24,2023  
    AA      buy     $33.95  15      Aug 4,2023
    AA      buy     $24.01  20      Oct 20, 2023
    AA      ?       $39.00          Dec 18, 2025

    T       buy     $20.57  10      July 25,2022
    T       buy     $16.01  15      Sep 23,2022
    T       buy     $14.00  20      Aug 4,2023
    T       trim    $23.16  35      Nov 29,2024  agv cost $17.834

3. Get Current Price
    AA  $46.43  Nov 29,2024

4. Cleaned and Processed

    Symbol  Action  Price   Qty     Date
    AA

Symbol  MOS     full-$  curr    qty date       std-qty std-a    tot-qty tot-a   ex-q    ex-a    Action

Example #1 trim
AA      $40     $80     $46.43  10  2023-03-24  10      $40     45      $30.89  35      $28.27  trim    
AA      $40     $80     $46.43  15  2023-08-04  25      $36.4   45      $30.89  20      $24.01  nothing
AA      $40     $80     $46.43  20  2023-10-20  45      $30.89  45      $30.89  0       $0      nothing 

Example #2 sell
T       $20     $30     $29.57  20  2024-11-29  20      $14     20      $14     0       $0      sell    

Example #3 buy 

Example #4 add

Example #5 nothing



https://www.kaggle.com/datasets/alessandrolobello/all-s-and-p100-open-price-stocks-forecast/data