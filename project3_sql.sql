create database hospital_project3;
use  hospital_project3;
select count(*) from project3;
describe project3;
alter table project3
modify age int;
alter table project3
modify registration_date date;
select count(patient_id) as number_of_patients,state from project3 group by state order by number_of_patients desc ;
with grouped as (select case
when age>=0 and age<=20 then "young adults"
when age>20 and age<=40 then "adults"
when age is null then "Unknown"
else "old"
end age_group,
count(*) as total_cases ,insurance_provider from project3 group by age_group,insurance_provider)select age_group,insurance_provider,total_cases,
ROUND(total_cases * 100/sum(total_cases) over (partition by age_group),2)as percentage from grouped order  by age_group;


select hospital_id,count(*) as total_cases,
sum(case when insurance_status='pending' then 1 else 0 end) as 'pending_cnt',
sum(case when insurance_status='active' then 1 else 0 end) as 'active_cnt',
sum(case when insurance_status='inactive' then 1 else 0 end) as 'inactive_cnt',
round(sum(case when insurance_status='pending' then 1 else 0 end)*100/count(*),2)as "pending_percentage"
from project3 group by hospital_id;




select year(registration_date) as yr,count(*) as patients
from project3
group by year(registration_date) order by yr;


select insurance_provider,count(*) as patients from project3
group by insurance_provider order by patients desc;