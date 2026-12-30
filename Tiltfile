if k8s_context() != 'kind-promote-dev':
    fail('Utiliser le cluster local kind-promote-dev.')

docker_build('promote-dev', 'app', live_update=[
    sync('app/main.py', '/tmp/main.py'),
    run('kill -TERM "$(cat /tmp/web.pid)"'),
])
watch_file('migrations/sql')
k8s_yaml(local('kubectl create configmap schema --from-file=migrations/sql --dry-run=client -o yaml'))
k8s_yaml('dev.yaml')
k8s_resource('promote-dev', port_forwards=['18080:8080'])
