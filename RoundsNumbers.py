import pandas as pd

# File paths for all three rounds
file_path_round_1 = "all_apps_wide_2024-09-06.csv"
file_path_round_2 = "all_apps_wide_2024-09-10.csv"
file_path_round_3 = "all_apps_wide_2024-09-12.csv"
time_file_path_round_1 = "PageTimes-2024-09-06.csv"
time_file_path_round_2 = "PageTimes-2024-09-10.csv"
time_file_path_round_3 = "PageTimes-2024-09-12.csv"

def process_round(df_round, time_data_round, round_name):
    # Step 1: Filter observations where 'participant._index_in_pages' is equal to 14 (people who finished the experiment)
    df_filtered = df_round[df_round['participant._index_in_pages'] == 14]
    observations_dropped_didnotfinish = len(df_round) - len(df_filtered)

    # Convert 'epoch_time_completed' from seconds to minutes
    time_data_round['epoch_time_completed'] = time_data_round['epoch_time_completed'] / 60  # converting from seconds to minutes

    # Group by 'participant_id_in_session' and calculate total time taken for each participant
    time_spent_per_participant = time_data_round.groupby('participant_id_in_session')['epoch_time_completed'].agg(
        total_time_taken=lambda x: max(x) - min(x)
    ).reset_index()

    # Merge the time data with the filtered dataset on 'participant.id_in_session'
    df_merged = pd.merge(df_filtered, time_spent_per_participant, left_on='participant.id_in_session',
                         right_on='participant_id_in_session')

    # Step 2: Filter participants who took less than 3 minutes or more than 30 minutes
    df_final = df_merged[(df_merged['total_time_taken'] >= 3) & (df_merged['total_time_taken'] <= 30)]
    observations_dropped_due_to_time = len(df_filtered) - len(df_final)

    # Step 3: Filter based on Q3 being answered correctly (correct answer = 2)
    correct_answer_q3 = 2
    df_filtered_q3 = df_final[df_final['section_one.1.player.q3'] == correct_answer_q3]
    observations_dropped_due_to_q3 = len(df_final) - len(df_filtered_q3)

    # Final number of remaining observations
    remaining_observations = len(df_filtered_q3)

    # Print results for the round
    print(f"Round {round_name} Results:")
    print(f"Observations dropped (did not finish): {observations_dropped_didnotfinish}")
    print(f"Observations dropped (due to time constraints): {observations_dropped_due_to_time}")
    print(f"Observations dropped (incorrect Q3): {observations_dropped_due_to_q3}")
    print(f"Remaining observations: {remaining_observations}")
    print("\n")

# Load datasets for all three rounds
df_round_1 = pd.read_csv(file_path_round_1)
df_round_2 = pd.read_csv(file_path_round_2)
df_round_3 = pd.read_csv(file_path_round_3)

time_data_round_1 = pd.read_csv(time_file_path_round_1)
time_data_round_2 = pd.read_csv(time_file_path_round_2)
time_data_round_3 = pd.read_csv(time_file_path_round_3)

# Process each round and display the results
process_round(df_round_1, time_data_round_1, "2024-09-06")
process_round(df_round_2, time_data_round_2, "2024-09-10")
process_round(df_round_3, time_data_round_3, "2024-09-12")
