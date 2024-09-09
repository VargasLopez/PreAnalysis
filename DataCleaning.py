# Data Cleaning file
import pandas as pd

file_path = "all_apps_wide_2024-09-06.csv"
df = pd.read_csv(file_path)

print(df.head())
print(df.describe())
print(df.columns.tolist())

# Drop observations where 'participant._index_in_pages' is not equal to 14 -people who did not finish-
df_filtered = df[df['participant._index_in_pages'] == 14]

# Calculate the number of observations before and after filtering
original_count = len(df)
filtered_count = len(df_filtered)
# Calculate how many observations were dropped
observations_dropped_didnotfinish = original_count - filtered_count

# Load the CSV file that contains the time each participant took in answering the experiment
time_file_path = "PageTimes-2024-09-06.csv"
time_data = pd.read_csv(time_file_path)

# Inspect the time data to understand its structure
time_data.head()

# Calculate total time taken by each participant
# First, group the data by participant and find the difference between the max and min 'epoch_time_completed'

# Convert 'epoch_time_completed' from seconds to minutes for easier calculation
time_data['epoch_time_completed'] = time_data['epoch_time_completed'] / 60  # converting from seconds to minutes

# Group by 'participant_id_in_session' and calculate the time difference for each participant
time_spent_per_participant = time_data.groupby('participant_id_in_session')['epoch_time_completed'].agg(
    total_time_taken=lambda x: max(x) - min(x)
).reset_index()

# Merge this time data with the original dataset on 'participant.id_in_session'
df_merged = pd.merge(df_filtered, time_spent_per_participant, left_on='participant.id_in_session',
                     right_on='participant_id_in_session')

# Filter out participants who took less than 3 minutes or more than 30 minutes
df_final = df_merged[(df_merged['total_time_taken'] >= 3) & (df_merged['total_time_taken'] <= 30)]

# Calculate the number of observations before and after the final filtering
initial_filtered_count = len(df_filtered)  # After filtering for participant._index_in_pages == 14
final_count = len(df_final)  # After applying time-based filters

# Calculate how many observations were dropped due to the time filter
observations_dropped_due_to_time = initial_filtered_count - final_count
print(observations_dropped_didnotfinish)
print(observations_dropped_due_to_time)
print(final_count)

# List of variables (columns) to drop -unnecessary variables-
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

# Drop the specified columns
df_final_dropped = df_final.drop(columns=columns_to_drop)

# Count the number of remaining columns
remaining_columns_count = len(df_final_dropped.columns)
print(remaining_columns_count)

# Filter based on Q3 being answered as '2' (correct answer)
correct_answer_q3_new = 2
df_filtered_q3_new = df_final_dropped[df_final_dropped['section_one.1.player.q3'] == correct_answer_q3_new]

# Calculate how many observations were dropped
initial_count_new = len(df_final_dropped)
final_count_new = len(df_filtered_q3_new)
observations_dropped_q3_new = initial_count_new - final_count_new
print(observations_dropped_q3_new)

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

# Apply the renaming
df_renamed_final = df_filtered_q3_new.rename(columns=simplified_renaming_final)

# Save the cleaned and processed dataset to a CSV file
output_file_path = 'processed_experiment_data.csv'
df_renamed_final.to_csv(output_file_path, index=False)
