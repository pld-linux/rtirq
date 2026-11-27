Summary:	Realtime IRQ thread system tunning
Name:		rtirq
Version:	20240905
Release:	1
License:	GPL v2
Group:		Applications
Source0:	https://www.rncbc.org/archive/%{name}-%{version}.tar.gz
# Source0-md5:	b04173e32987f10ffb7f35fcbe719bd3
URL:		http://alsa.opensrc.org/Rtirq
BuildRequires:	rpmbuild(macros) >= 1.647
Requires(post,preun,postun):	systemd-units >= 38
Requires:	systemd-units >= 0.38
Requires:	procps
Requires:	util-linux
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Startup scripts for tunning the realtime scheduling policy and
priority of relevant IRQ service threads, featured for a
realtime-preempt enabled kernel configuration.

%prep
%setup -q

%build

%install
rm -rf $RPM_BUILD_ROOT

install -d $RPM_BUILD_ROOT{%{_sbindir},%{_sysconfdir},%{systemdunitdir}}

install -p rtirq.sh $RPM_BUILD_ROOT%{_sbindir}/rtirq
cp -p rtirq.conf $RPM_BUILD_ROOT%{_sysconfdir}/rtirq.conf
cp -p rtirq.service $RPM_BUILD_ROOT%{systemdunitdir}/rtirq.service
cp -p rtirq-resume.service $RPM_BUILD_ROOT%{systemdunitdir}/rtirq-resume.service

%clean
rm -rf $RPM_BUILD_ROOT

%post
%systemd_post rtirq.service rtirq-resume.service

%preun
%systemd_preun rtirq.service rtirq-resume.service

%postun
%systemd_reload

%files
%defattr(644,root,root,755)
%doc README.md
%attr(755,root,root) %{_sbindir}/rtirq
%config(noreplace) %verify(not md5 mtime size) %{_sysconfdir}/rtirq.conf
%{systemdunitdir}/rtirq.service
%{systemdunitdir}/rtirq-resume.service
