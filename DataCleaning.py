# Data Cleaning file
import pandas as pd

# File paths for all three rounds
file_path_round_1 = "all_apps_wide_2024-09-06.csv"
file_path_round_2 = "all_apps_wide_2024-09-10.csv"
file_path_round_3 = "all_apps_wide_2024-09-12.csv"
time_file_path_round_1 = "PageTimes-2024-09-06.csv"
time_file_path_round_2 = "PageTimes-2024-09-10.csv"
time_file_path_round_3 = "PageTimes-2024-09-12.csv"

# Load datasets for all three rounds
df_round_1 = pd.read_csv(file_path_round_1)
df_round_2 = pd.read_csv(file_path_round_2)
df_round_3 = pd.read_csv(file_path_round_3)

# Step 1: Filter observations where 'participant._index_in_pages' is equal to 14 (people who finished the experiment)
df_filtered_round_1 = df_round_1[df_round_1['participant._index_in_pages'] == 14]
df_filtered_round_2 = df_round_2[df_round_2['participant._index_in_pages'] == 14]
df_filtered_round_3 = df_round_3[df_round_3['participant._index_in_pages'] == 14]

# Load time data for all three rounds
time_data_round_1 = pd.read_csv(time_file_path_round_1)
time_data_round_2 = pd.read_csv(time_file_path_round_2)
time_data_round_3 = pd.read_csv(time_file_path_round_3)

# Convert 'epoch_time_completed' from seconds to minutes for all rounds
time_data_round_1['epoch_time_completed'] = time_data_round_1['epoch_time_completed'] / 60
time_data_round_2['epoch_time_completed'] = time_data_round_2['epoch_time_completed'] / 60
time_data_round_3['epoch_time_completed'] = time_data_round_3['epoch_time_completed'] / 60

# Group by 'participant_id_in_session' and calculate total time taken for each participant
time_spent_per_participant_round_1 = time_data_round_1.groupby('participant_id_in_session')['epoch_time_completed'].agg(
    total_time_taken=lambda x: max(x) - min(x)
).reset_index()

time_spent_per_participant_round_2 = time_data_round_2.groupby('participant_id_in_session')['epoch_time_completed'].agg(
    total_time_taken=lambda x: max(x) - min(x)
).reset_index()

time_spent_per_participant_round_3 = time_data_round_3.groupby('participant_id_in_session')['epoch_time_completed'].agg(
    total_time_taken=lambda x: max(x) - min(x)
).reset_index()

# Merge the time data with the filtered datasets for each round
df_merged_round_1 = pd.merge(df_filtered_round_1, time_spent_per_participant_round_1, left_on='participant.id_in_session',
                             right_on='participant_id_in_session')
df_merged_round_2 = pd.merge(df_filtered_round_2, time_spent_per_participant_round_2, left_on='participant.id_in_session',
                             right_on='participant_id_in_session')
df_merged_round_3 = pd.merge(df_filtered_round_3, time_spent_per_participant_round_3, left_on='participant.id_in_session',
                             right_on='participant_id_in_session')

# Step 2: Filter participants who took less than 3 minutes or more than 30 minutes
df_final_round_1 = df_merged_round_1[(df_merged_round_1['total_time_taken'] >= 3) & (df_merged_round_1['total_time_taken'] <= 30)]
df_final_round_2 = df_merged_round_2[(df_merged_round_2['total_time_taken'] >= 3) & (df_merged_round_2['total_time_taken'] <= 30)]
df_final_round_3 = df_merged_round_3[(df_merged_round_3['total_time_taken'] >= 3) & (df_merged_round_3['total_time_taken'] <= 30)]

# Step 3: Filter based on Q3 being answered correctly (correct answer = 2)
correct_answer_q3 = 2
df_filtered_q3_round_1 = df_final_round_1[df_final_round_1['section_one.1.player.q3'] == correct_answer_q3]
df_filtered_q3_round_2 = df_final_round_2[df_final_round_2['section_one.1.player.q3'] == correct_answer_q3]
df_filtered_q3_round_3 = df_final_round_3[df_final_round_3['section_one.1.player.q3'] == correct_answer_q3]

# Combine the final cleaned datasets from all three rounds
df_combined_final = pd.concat([df_filtered_q3_round_1, df_filtered_q3_round_2, df_filtered_q3_round_3], ignore_index=True)

# Dropping unnecessary columns
columns_to_drop = [
    'participant.id_in_session', 'participant.code', 'participant._is_bot', 'participant._index_in_pages',
    'participant._max_page_index', 'participant._current_app_name', 'participant._current_page_name',
    'participant.time_started_utc', 'participant.visited', 'participant.mturk_worker_id',
    'participant.mturk_assignment_id', 'participant.consent', 'participant.payoff',
    'session.label', 'session.mturk_HITId', 'session.mturk_HITGroupId', 'session.comment',
    'session.is_demo', 'session.config.completionlink', 'session.config.real_world_currency_per_point',
    'consent.1.player.id_in_group', 'consent.1.player.role', 'consent.1.player.payoff',
    'consent.1.player.consent', 'consent.1.player.is_mobile', 'consent.1.group.id_in_subsession',
    'consent.1.subsession.round_number', 'section_one.1.player.id_in_group', 'section_one.1.player.role',
    'section_one.1.player.payoff', 'section_one.1.player.prolific_id', 'section_one.1.group.id_in_subsession',
    'section_one.1.subsession.round_number', 'section_two.1.player.id_in_group',
    'section_two.1.player.role', 'section_two.1.player.payoff', 'section_two.1.group.id_in_subsession',
    'section_two.1.subsession.round_number', 'payment_info.1.player.id_in_group',
    'payment_info.1.player.role', 'payment_info.1.player.payoff', 'payment_info.1.subsession.round_number',
    'payment_info.1.group.id_in_subsession', 'participant_id_in_session'
]

df_final_dropped = df_combined_final.drop(columns=columns_to_drop)

# Renaming variables with simplified names
simplified_renaming_final = {
    'participant.label': 'participant_id',
    'participant.framing': 'framing_group',
    'session.code': 'session_id',
    'session.config.participation_fee': 'participation_fee',
    'session.config.name': 'session_name',
    'section_one.1.player.framing': 'checkframing',
    'section_one.1.player.q5': 'support_gm_ban',
    'section_one.1.player.q6': 'perceived_support_others',
    'section_one.1.player.q7': 'importance_cultural_factors',
    'section_one.1.player.q8': 'protect_native_maize',
    'section_one.1.player.q9': 'health_risks_gm',
    'section_one.1.player.q10': 'environmental_risks_gm',
    'section_one.1.player.q11': 'familiarity_gmo',
    'section_one.1.player.q12': 'importance_info_rights',
    'section_one.1.player.q13': 'importance_cultural_identity',
    'section_one.1.player.q1': 'pre_existing_attitude_gmos',
    'section_one.1.player.q2': 'importance_maize_culture',
    'section_one.1.player.q3': 'attention_check',
    'section_one.1.player.q4': 'manipulation_check',
    'section_two.1.player.q14': 'age',
    'section_two.1.player.q15': 'gender',
    'section_two.1.player.q16': 'education',
    'section_two.1.player.q17': 'employment',
    'section_two.1.player.q18': 'marital_status',
    'section_two.1.player.q19': 'children_in_household',
    'section_two.1.player.q20': 'political_preference',
    'section_two.1.player.q21': 'location',
    'section_two.1.player.q22': 'urban_or_rural',
    'payment_info.1.player.commentmore': 'comments_ban',
    'total_time_taken': 'time_spent'
}

df_renamed_final = df_final_dropped.rename(columns=simplified_renaming_final)

# Save the cleaned and processed dataset to a CSV file
output_file_path = 'processed_experiment_data.csv'
df_renamed_final.to_csv(output_file_path, index=False)
