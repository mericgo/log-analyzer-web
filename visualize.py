import matplotlib.pyplot as plt
import os
def plot_agg(agg_df, save_path=None):
    fig, ax = plt.subplots(figsize=(10,4))
    ax.plot(agg_df['timestamp'], agg_df['count'], label='Total Events')
    ax.plot(agg_df['timestamp'], agg_df['errors'], label='Errors')
    ax.scatter(agg_df[agg_df['anomaly']]['timestamp'], agg_df[agg_df['anomaly']]['errors'], label='Anomalies', marker='x', s=80)
    ax.legend()
    ax.set_title('Events & Errors over time (anomalies marked)')
    ax.set_xlabel('Time')
    ax.set_ylabel('Count')
    fig.autofmt_xdate()
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        fig.savefig(save_path)
        plt.close(fig)
    else:
        plt.show()
