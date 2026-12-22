from app13 import *
from unittest.mock import patch
import tempfile
app=W.QApplication([]);app.setStyle('Fusion')
def fake(*a):
 n=a[-1]
 if a[0]=='nmcli':return '30 (disconnected)'
 if n=='default':return json.dumps([dict(dev=d,metric=m,gateway='192.0.2.1') for d,m in zip(['eth0','wlan0','wlan1'],[100,602,603])])
 if n=='1.1.1.1':return '1.1.1.1 via 192.0.2.1 dev eth0'
 if a[0]=='ip':return 'inet 192.0.2.180/24'
 if a[0]=='iw':
  if a[2]=='wlan2':return 'Not connected.'
  return 'Connected to example\n SSID: SECRET\n signal: -40 dBm\n'+(' freq: 5765.0\n tx bitrate: 866.7 MBit/s VHT-MCS 9' if a[2]=='wlan0' else ' freq: 2437.0\n tx bitrate: 130.0 MBit/s MCS 15')
 if '-i' in a:return 'driver: '+{'eth0':'','wlan0':'iwlwifi'}.get(n,'rtw89_8852au')+'\nfirmware-version: sample firmware\nbus-info: 2-1.1:1.0'
 return 'Supported link modes:   10baseT/Half 10baseT/Full\n     100baseT/Full\n     1000baseT/Full\nAdvertised link modes: 1000baseT/Full\n Speed: 100Mb/s\n Duplex: Full\n Auto-negotiation: on\n Link detected: yes'
with tempfile.TemporaryDirectory() as td,patch('app13.ROOT',Path(td)),patch('app13.run',fake):
 for name in ['eth0','wlan0','wlan1','wlan2']:
  p=Path(td)/name;p.mkdir();(p/'type').write_text('1')
 rows,primary=scan();rows[0]['bus']='';rows[1]['bus']='0000:00:14.3'
assert primary=='eth0' and rows[0]['local']==1000 and not rows[0]['peer']
assert [d['rate'] for d in rows]==[100,866.7,130,0]
assert cable('Link partner advertised link modes: 100baseT/Full')['peer']==100
ui=Dashboard(True);ui.showdata(rows,primary);ui.resize(1080,835);ui.show();app.processEvents()
ui.table.selectRow(1);app.processEvents();ui.table.selectRow(3);app.processEvents();assert ui.act.isEnabled();ui.grab().save('overview.png');ui.table.selectRow(1);ui.resize(940,668);app.processEvents();ui.grab().save('compact.png');ui.private.click();app.processEvents()
assert not ui.banner.art.isNull() and not ui.windowIcon().isNull()
assert ui.fields[4][1].text()=='SECRET'
ui.copy.click();report=app.clipboard().text();assert 'SECRET' not in report and '192.0.2.' not in report
ui.private.click();assert ui.fields[4][1].text()=='Hidden'
import copy,math
ui.resize(1080,865);ui.tabs.setCurrentIndex(1)
for k in range(61):
 fake_rows=copy.deepcopy(rows)
 for i,r in enumerate(fake_rows):
  r['stamp']=100+2*k;r['counts']=[0]*8
  if i==3:continue
  if i:r['signal']=str(-42+round(4*math.sin(k/3+i)))+' dBm'
  r['counts']=[sum(int((1.2+math.sin(j/4+i)*.6+math.cos(j*4)*.3)*m) for j in range(k)) for m in [5000000//(1+8*i),500000//(i+1),750,320,0,0,0,0]]
 ui.showdata(fake_rows,primary)
app.processEvents();ui.grab().save('traffic.png')
assert len(ui.history['eth0'])==60
assert measure(dict(fake_rows[0],stamp=224,counts=[250000,500000]),dict(fake_rows[0],stamp=222,counts=[0,0]))==(1.,2.,None)
ui.toggle.click();assert not ui.timer.isActive()
ui.accept([],primary,'');assert len(ui.rows)==4
ui.toggle.click();assert ui.timer.isActive()
ui.big.click();app.processEvents();ui.tabs.setCurrentIndex(2);ui.combo.setCurrentIndex(1);assert 'iwlwifi' in ui.hardware.toPlainText()
ui.tabs.setCurrentIndex(3);app.processEvents()
assert 'Cat5e' in ui.diagnosis.text()
ui.showdata(rows[:2],primary);assert len(ui.charts)==2
ui.showdata([],'');assert not ui.copy.isEnabled()
ui.close()
live=Dashboard();live.show();live.worker.wait();app.processEvents();assert live.refresh.isEnabled();live.close()
print('PASS')
check=Checks();check.iface='eth0';check.gateway='192.0.2.1';answers=[];check.result.connect(answers.append)
with patch('app13.run',side_effect=['time=1.23 ms','test','200']):check.run()
assert '1.23 ms' in answers[-1] and 'HTTP 200' in answers[-1]
with patch('app13.run',return_value=''):check.run()
assert 'No reply' in answers[-1] and 'No verified response' in answers[-1]
print('Diagnostics UI simulation passed')
entry=('/example/ap',b'Test SSID','wpa-psk',67,'5 GHz')
args=profile('wlan2','/example/device',entry,'test-only').unpack()
assert args[-1]['persist']=='volatile' and args[0]['connection']['interface-name']=='wlan2'
job=NetworkJob();job.name='wlan2';job.index='15';job.action='join';job.path='/example/device';job.secret='test-only';job.entry=entry
received=[];job.ready.connect(received.append)
with patch('app13.device',return_value=job.path),patch('app13.read',return_value='15'),patch('app13.prop',side_effect=[30,list(entry[1]),2]),patch('app13.call',return_value=('/example/config','/example/active',{})):
 job.run();assert received[-1].startswith('Connected') and not job.secret
with patch('app13.device',return_value=job.path),patch('app13.read',return_value='15'),patch('app13.prop',return_value=100),patch('app13.call') as mock:
 job.run();assert not mock.called
job.action='leave';job.active='/example/old'
with patch('app13.device',return_value=job.path),patch('app13.read',return_value='15'),patch('app13.prop',side_effect=[100,'/example/new']),patch('app13.call') as mock:
 job.run();assert not mock.called
with patch('app13.device',return_value=job.path),patch('app13.read',return_value='15'),patch('app13.prop',side_effect=[100,job.active]),patch('app13.call') as mock:
 job.run();assert mock.call_args.args[2]=='Disconnect'
dlg=Join(None,'wlan2',[entry]);dlg.pw.setText('exampleonly');assert dlg.pw.echoMode()==W.QLineEdit.Password
print('Wi-Fi simulations passed')
