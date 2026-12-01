%define kealibs asiodns asiolink cc config cryptolink d2srv database dhcp dhcp_ddns dhcpsrv dns eval exceptions hooks http log log-interprocess process cfgrpt stats tcp util util-io
%define devel %mklibname -d kea

Name:		kea
Version:	3.2.1
Release:	1
Source0:	https://downloads.isc.org/isc/kea/%{version}/kea-%{version}.tar.xz
Patch0:		kea-3.2.0-no-Lusrlib.patch
Summary:	A DHCPv4 and DHCPv6 server
URL:		https://www.isc.org/kea/
License:	MPL-2.0
Group:		Servers
BuildRequires:	bison
BuildRequires:	flex
BuildRequires:	boost-devel
BuildRequires:	python
BuildRequires:	pkgconfig(log4cplus)
BuildRequires:	pkgconfig(openssl)
BuildSystem:	meson
BuildOption:	-Dcrypto=openssl
BuildOption:	-Dmysql=disabled
BuildOption:	-Dpostgresql=disabled
BuildOption:	-Dnetconf=disabled
BuildOption:	-Dkrb5=disabled
BuildOption:	-Dtests=disabled
BuildOption:	-Dfuzz=disabled
BuildOption:	-Drunstatedir=%{_rundir}

%description
Kea provides DHCPv4 and DHCPv6 servers, a dynamic DNS update module,
a portable DHCP library, and the perfdhcp benchmarking tool. The DHCP
servers expose the management REST API themselves.

%(for lib in %{kealibs}; do
cat <<EOF
%package -n %{_lib}kea-$lib
Summary:	KEA $lib library
Group:		System/Libraries
EOF
if [ "$lib" = config ]; then
cat <<EOF
Obsoletes:	%{_lib}kea-cfgclient < 3
EOF
elif [ "$lib" = dhcp ]; then
cat <<EOF
Obsoletes:	%{_lib}kea-dhcp++ < 3
EOF
elif [ "$lib" = dns ]; then
cat <<EOF
Obsoletes:	%{_lib}kea-dns++ < 3
EOF
fi
cat <<EOF

%description -n %{_lib}kea-$lib
KEA $lib library

%files -n %{_lib}kea-$lib
%{_libdir}/libkea-$lib.so*
EOF
done)

%package -n %{devel}
Summary:	Development files for the KEA DHCP libraries
Group:		Development/C
%(
for lib in %{kealibs}; do
echo "Requires: %{_lib}kea-$lib = %{EVRD}"
done)

%description -n %{devel}
Development files for the KEA DHCP libraries

%files -n %{devel}
%{_includedir}/kea
%{_libdir}/pkgconfig/kea.pc

%prep
%autosetup -p1

%files
%dir %{_sysconfdir}/kea
%dir %{_sysconfdir}/kea/radius
%config(noreplace) %{_sysconfdir}/kea/radius/dictionary
%config(noreplace) %{_sysconfdir}/kea/keactrl.conf
%config(noreplace) %{_sysconfdir}/kea/kea-dhcp4.conf
%config(noreplace) %{_sysconfdir}/kea/kea-dhcp6.conf
%config(noreplace) %{_sysconfdir}/kea/kea-dhcp-ddns.conf
%{_sbindir}/kea-admin
%{_sbindir}/kea-dhcp-ddns
%{_sbindir}/kea-dhcp4
%{_sbindir}/kea-dhcp6
%{_sbindir}/kea-lfc
%{_sbindir}/kea-shell
%{_sbindir}/keactrl
%{_sbindir}/perfdhcp
%{_bindir}/kea-msg-compiler
%dir %attr(0750,root,root) %{_localstatedir}/log/kea
%dir %attr(0750,root,root) %{_localstatedir}/lib/kea
%dir %attr(0750,root,root) %{_rundir}/kea
%{_datadir}/kea
%doc %{_docdir}/kea
%{_libdir}/kea
%{python_sitelib}/kea
