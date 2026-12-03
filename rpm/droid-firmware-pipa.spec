Name:       droid-firmware-pipa
Version:    1
Release:    1
Summary:    Firmware for Xiaomi Pad 6 (pipa)
License:    Proprietary and LicenseRef-LICENSE.qcom and LicenseRef-LICENSE.QualcommAtheros_ath10k
BuildArch:  noarch
Source0:    %{name}-%{version}.tar.bz2

%description
Remoteproc, GPU, Wi-Fi, Bluetooth, touchscreen, speaker amplifier and wireless
charger firmware for pipa, plus the sensor (SLPI) data hexagonrpcd serves:
sensor config, registry, socinfo and the sdsp libraries. Device blobs come from
github.com/pipa-mainline/xiaomi-pipa-firmware, the rest from linux-firmware.

%prep
%autosetup -n %{name}-%{version}

%build

%install
mkdir -p %{buildroot}/lib/firmware
cp -a firmware/* %{buildroot}/lib/firmware/
find %{buildroot}/lib/firmware -type f -exec chmod 0644 {} +
mkdir -p %{buildroot}%{_datadir}/qcom
cp -a qcom/* %{buildroot}%{_datadir}/qcom/
find %{buildroot}%{_datadir}/qcom -type d -exec chmod 0755 {} +
find %{buildroot}%{_datadir}/qcom -type f -exec chmod 0644 {} +

%files
%license LICENSE.qcom NOTICE.qcom LICENSE.QualcommAtheros_ath10k NOTICE.qca
/lib/firmware/*
%{_datadir}/qcom
