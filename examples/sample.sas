%macro report(ds);
  proc print data=&ds;
  run;
%mend report;

data sales;
  set raw.sales;
  total = price * qty;
run;

proc sql;
  create table top as select * from sales where total > 100;
quit;

proc means data=sales;
  var total;
run;

proc freq data=sales;
  tables region;
run;
