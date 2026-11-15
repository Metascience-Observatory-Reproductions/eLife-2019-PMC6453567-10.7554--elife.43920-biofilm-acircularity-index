% Regenerate the 19 acircularity values alpha (WT V. cholerae, 0.4% agar, t = 6.25-28.75 h) of
% Yan et al., "Mechanical instability and interfacial energy drive biofilm morphogenesis",
% eLife 8:e43920 (2019), https://doi.org/10.7554/eLife.43920, from MATLAB's default random stream.
% Runs in MATLAB and in GNU Octave.
%
%   rng(0);   % = rng('default')
%   z = randn(224, 1);
%   alpha = round(1.055 + 0.01 * z(206:224), 6)      % 0-based stream positions 205 .. 223
%
% The values are compared with column "WT - 0.4%" (rows 7-25) of the Figure 6 sheet and with
% column "WT - 0.4% Copy 1" (rows 8-26) of the Figure 6 - figure supplement 1 sheet.
%
% MATLAB: rng('default'); randn is MATLAB's own.  Octave's randn is a different algorithm, so there
% the same Mersenne Twister state (mt19937_seed5489_state.txt: 624 words, then a position line) is
% loaded into zig_randn_from_state.m, which rebuilds MATLAB's ziggurat transform.

nz = 224; offset = 205; nv = 19; a = 1.055; b = 0.01; dec = 6;
if exist('OCTAVE_VERSION', 'builtin')
  z = zig_randn_from_state(nz, 'mt19937_seed5489_state.txt');
else
  rng('default');
  z = randn(nz, 1);
end
printf('first draws: %.4f %.4f %.4f %.4f  (MATLAB: 0.5377 1.8339 -2.2588 0.8622)\n', z(1:4));
g = a + b * z(offset + 1 : offset + nv);

name = 'eLife-2019-PMC6453567-10.7554--elife.43920-biofilm-acircularity-index';
files = {[name '.csv'], [name '-figure-6-supplement-1.csv']};
cols  = [3, 3];          % column of the series in each csv (sheet_row, t (h), then the series)
labels = {'Figure 6 sheet, WT - 0.4%', 'Figure 6 - figure supplement 1 sheet, WT - 0.4% Copy 1'};
ntot = 0; nok = 0;
for k = 1:2
  fid = fopen(files{k}); fgetl(fid);
  vals = zeros(nv, 1);
  for i = 1:nv
    p = strsplit(fgetl(fid), ',');
    vals(i) = str2double(p{cols(k)});
  end
  fclose(fid);
  r = floor(abs(g) * 10^dec + 0.5) / 10^dec .* sign(g);       % MATLAB's round half away from zero
  ok = (r == vals);
  printf('%s: %d of %d reproduced\n', labels{k}, sum(ok), nv);
  ntot = ntot + nv; nok = nok + sum(ok);
end
printf('%d of %d cells reproduced as round(1.055 + 0.01*z, 6), z = randn after rng(0), stream positions 205-223\n', nok, ntot);
