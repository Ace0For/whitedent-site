import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';

export function loadModel(containerId, modelUrl) {

    const container = document.getElementById(containerId);
    if (!container) return;

    // Очистка контейнера
    container.innerHTML = '';

    // ---------- LOADER ----------
    const loaderDiv = document.createElement('div');
    loaderDiv.className = 'loader-overlay';

    loaderDiv.innerHTML = `
        <div style="color:#666;font-size:0.9rem;">Loading...</div>
        <div class="progress-bar">
            <div class="progress-fill"></div>
        </div>
    `;

    container.appendChild(loaderDiv);

    const progressFill = loaderDiv.querySelector('.progress-fill');

    // ---------- SCENE ----------
    const scene = new THREE.Scene();
    scene.background = null;

    // ---------- CAMERA ----------
    const camera = new THREE.PerspectiveCamera(
        45,
        container.clientWidth / container.clientHeight,
        0.1,
        100
    );

    // ---------- RENDERER ----------
    const renderer = new THREE.WebGLRenderer({
        antialias: true,
        alpha: true
    });

    renderer.setSize(container.clientWidth, container.clientHeight);
    renderer.setPixelRatio(window.devicePixelRatio);

    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.0;

    container.appendChild(renderer.domElement);

    // ---------- CONTROLS ----------
    const controls = new OrbitControls(camera, renderer.domElement);

    controls.enableDamping = true;
    controls.minDistance = 0.5;
    controls.maxDistance = 20;

    // ---------- ENVIRONMENT ----------
    const pmremGenerator = new THREE.PMREMGenerator(renderer);

    scene.environment =
        pmremGenerator.fromScene(
            new RoomEnvironment(renderer)
        ).texture;

    // ---------- MODEL LOADER ----------
    const loader = new GLTFLoader();

    loader.load(

        modelUrl,

        // ===== SUCCESS =====
        (gltf) => {

            const model = gltf.scene;

            scene.add(model);

            fitCameraToObject(camera, model, controls);

            // Скрываем лоадер
            loaderDiv.style.opacity = '0';

            setTimeout(() => {
                loaderDiv.remove();
            }, 300);
        },

        // ===== PROGRESS =====
        (xhr) => {

            if (xhr.total && progressFill) {

                const percent = (xhr.loaded / xhr.total) * 100;

                progressFill.style.width = percent + '%';

            }

        },

        // ===== ERROR =====
        (error) => {

            console.error('Ошибка загрузки модели:', error);

            loaderDiv.innerHTML = `
                <div class="error-msg">
                    ❌ Ошибка загрузки<br>
                    <small>Проверьте файл модели</small>
                </div>
            `;
        }
    );

    // ---------- RENDER LOOP ----------
    function animate() {

        requestAnimationFrame(animate);

        controls.update();

        renderer.render(scene, camera);
    }

    animate();

    // ---------- RESIZE ----------
    window.addEventListener('resize', () => {

        const width = container.clientWidth;
        const height = container.clientHeight;

        camera.aspect = width / height;
        camera.updateProjectionMatrix();

        renderer.setSize(width, height);

    });

}



// ---------- CAMERA FIT FUNCTION ----------
function fitCameraToObject(camera, object, controls) {

    const box = new THREE.Box3().setFromObject(object);

    const center = box.getCenter(new THREE.Vector3());
    const size = box.getSize(new THREE.Vector3());

    const maxDim = Math.max(size.x, size.y, size.z);

    // Центрируем модель
    object.position.sub(center);

    // Масштабируем если модель слишком большая
    const scaleFactor = 1 / maxDim;
    object.scale.setScalar(scaleFactor);

    // Пересчитываем размеры после масштабирования
    const scaledSize = size.clone().multiplyScalar(scaleFactor);
    const scaledMaxDim = Math.max(
        scaledSize.x,
        scaledSize.y,
        scaledSize.z
    );

    const fov = camera.fov * (Math.PI / 180);

    let cameraZ = Math.abs(
        scaledMaxDim / 2 / Math.tan(fov / 0.7)
    );

    cameraZ *= 2;

    camera.position.set(
        cameraZ * 1.5,
        cameraZ,
        cameraZ * 1.5
    );

    camera.lookAt(0, 0, 0);

    controls.target.set(0, 0, 0);
    controls.update();

}