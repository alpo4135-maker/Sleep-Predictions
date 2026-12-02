import argparse
from data_loader import load_data
from sleep_model import profile, factor_values, score, improve
from plot_results import plot_results

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--age',type=int,required=True)
    p.add_argument('--gender',choices=['men','women'],required=True)
    p.add_argument('--occupation',choices=['government','professional','farmer','industrial/construction','business/service','student','other'],required=True)
    for name in ['smoking','drinking','pet']:
        p.add_argument('--'+name,choices=['yes','no'],required=True)
    p.add_argument('--pet-years',type=float,default=0)
    user = profile(**vars(p.parse_args()))
    data = load_data()
    values = factor_values(data,user)
    improved, suggestions = improve(data,user)
    current, future = score(values), score(factor_values(data,improved))
    print(f'Current index: {current:.2f}/100\nImproved index: {future:.2f}/100\nChange: {future-current:.2f} points')
    print('Suggestions:', '; '.join(suggestions) or 'No changes identified in modeled habits.')
    print('Highest group prevalence:', max(values,key=values.get))
    print('Exploratory index only; not a clinical prediction or causal estimate.')
    plot_results(current,future,values)
if __name__ == '__main__':
    main()

