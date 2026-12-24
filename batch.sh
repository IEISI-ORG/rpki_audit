
./cone-calculator -input results/relationships.csv -output final_as_rank.csv

python3 rov_global_audit_v13.py

exit 1

python3 analyze_cone_quality.py

python3 update_apnic_data.py rov_audit_v12.csv

python3 find_missing_data.py --save

